#!/usr/bin/env python3
"""Parallel OpenCode swarm runner (Muse Ember research/QA + DeepSeek Flash implementation).

Each task is a Markdown instruction file  prompts/<wave>/<task>.md  with a front-matter header:

    ---
    id: jra                                  # unique worker id (log file = logs/<id>.log)
    model: opencode-go/muse-ember-1.1-free   # or opencode-go/deepseek-v4.1-flash
    timeout: 900                             # seconds per attempt
    outputs: data/jra.json                   # comma separated files that must exist afterwards
    validate: json                           # json | exists   (json => every *.json output must parse)
    attach: output/x.png                     # optional, comma separated, passed with -f (Muse only for images)
    ---
    <instructions in Japanese/English>

The agent is given a short ASCII message that tells it to read the instruction file, so no
multi-line / non-ASCII text ever travels through the Windows command line.

Stability rules (CLAUDE.md):
  * stdin=subprocess.DEVNULL, per-attempt timeout, max 1 automatic retry
  * per-worker log files (logs/<id>.attempt<N>.log) and per-worker output files
  * images are never attached to DeepSeek (hard error)

Usage:
    python scripts/run_swarm.py --wave wave1
    python scripts/run_swarm.py --wave wave2 --only sim_a,sim_b
    python scripts/run_swarm.py --wave wave4qa --max-workers 2
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = ROOT / "logs"
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}
DEEPSEEK = "opencode-go/deepseek-v4.1-flash"
MUSE = "opencode-go/muse-ember-1.1-free"
ALLOWED_MODELS = {DEEPSEEK, MUSE}
MAX_RETRY = 1


def opencode_exe() -> str:
    """Prefer the native exe (avoids cmd.exe re-quoting of the .cmd shim)."""
    native = Path(os.environ.get("APPDATA", "")) / "npm" / "node_modules" / "opencode-ai" / "bin" / "opencode.exe"
    if native.exists():
        return str(native)
    found = shutil.which("opencode")
    if not found:
        sys.exit("opencode not found on PATH")
    return found


@dataclass
class Task:
    id: str
    model: str
    timeout: int
    outputs: list[str]
    validate: str
    attach: list[str]
    prompt_file: Path
    result: dict = field(default_factory=dict)


def parse_task(path: Path) -> Task:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"{path}: missing front-matter")
    _, head, _body = text.split("---", 2)
    meta: dict[str, str] = {}
    for line in head.strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.split("#", 1)[0].strip()
    split = lambda s: [x.strip() for x in s.split(",") if x.strip()]  # noqa: E731
    t = Task(
        id=meta["id"],
        model=meta["model"],
        timeout=int(meta.get("timeout", "600")),
        outputs=split(meta.get("outputs", "")),
        validate=meta.get("validate", "exists"),
        attach=split(meta.get("attach", "")),
        prompt_file=path,
    )
    if t.model not in ALLOWED_MODELS:
        raise ValueError(f"{path}: model {t.model} not allowed (use {sorted(ALLOWED_MODELS)})")
    if t.model == DEEPSEEK and any(Path(a).suffix.lower() in IMAGE_EXT for a in t.attach):
        raise ValueError(f"{path}: images must not be attached to DeepSeek (CLAUDE.md rule)")
    return t


def validate_outputs(t: Task, started: float) -> str | None:
    """Return None if OK, else a human-readable reason."""
    for o in t.outputs:
        p = ROOT / o
        if not p.exists():
            return f"missing output {o}"
        if p.stat().st_mtime < started - 5 and t.validate != "exists-any":
            return f"output {o} was not (re)written in this attempt"
        if t.validate == "json" and p.suffix == ".json":
            try:
                json.loads(p.read_text(encoding="utf-8"))
            except Exception as e:  # noqa: BLE001
                return f"invalid JSON in {o}: {e}"
    return None


def kill_leftovers(title: str) -> None:
    """subprocess.run(timeout=...) kills only the direct child; reap its process tree by title."""
    if os.name != "nt":
        return
    ps = (
        "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*" + title + "*' } "
        "| ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }"
    )
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], stdin=subprocess.DEVNULL,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=60, check=False)


def run_task(t: Task, exe: str) -> dict:
    rel = t.prompt_file.relative_to(ROOT).as_posix()
    hist = []
    reason = None
    for attempt in range(1 + MAX_RETRY):
        msg = (f"Read the UTF-8 instruction file {rel} with your read tool and carry out ALL of its "
               f"instructions completely and autonomously. Never ask questions; the user is not present. "
               f"The working directory is the repository root.")
        if attempt:
            msg += (f" RETRY {attempt}: the previous attempt failed validation ({reason}). Partial outputs "
                    f"from the previous attempt may exist; reuse them and finish the job.")
        title = f"swarm-{t.id}-a{attempt}"
        # message first: `-f` is a greedy array option and would swallow a trailing positional message
        cmd = [exe, "run", msg, "-m", t.model, "--auto", "--title", title, "--dir", str(ROOT)]
        for a in t.attach:
            cmd += ["-f", str(ROOT / a)]
        log = LOGS / f"{t.id}.attempt{attempt}.log"
        t0 = time.time()
        status = "ok"
        with log.open("w", encoding="utf-8", errors="replace") as lf:
            lf.write(f"# {dt.datetime.now().isoformat()} {' '.join(c for c in cmd if c != msg)} <msg>\n# msg: {msg}\n\n")
            lf.flush()
            try:
                cp = subprocess.run(cmd, cwd=ROOT, stdin=subprocess.DEVNULL, stdout=lf,
                                    stderr=subprocess.STDOUT, timeout=t.timeout, check=False,
                                    env={**os.environ, "PYTHONIOENCODING": "utf-8"})
                rc = cp.returncode
            except subprocess.TimeoutExpired:
                rc = None
                status = "timeout"
                kill_leftovers(title)
        dur = round(time.time() - t0, 1)
        reason = validate_outputs(t, t0)
        if status == "ok" and rc not in (0, None):
            status = f"exit{rc}"
        hist.append({"attempt": attempt, "status": status, "returncode": rc, "seconds": dur,
                     "validation": reason or "pass", "log": log.relative_to(ROOT).as_posix()})
        print(f"[{t.id}] attempt {attempt}: {status} in {dur}s, validation={reason or 'pass'}", flush=True)
        if reason is None:
            break
    ok = reason is None
    return {"id": t.id, "model": t.model, "ok": ok, "attempts": hist,
            "seconds_total": round(sum(h["seconds"] for h in hist), 1)}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wave", required=True, help="directory name under prompts/")
    ap.add_argument("--only", default="", help="comma separated task ids")
    ap.add_argument("--max-workers", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    LOGS.mkdir(exist_ok=True)
    files = sorted((ROOT / "prompts" / a.wave).glob("*.md"))
    tasks = [parse_task(f) for f in files]
    if a.only:
        keep = set(a.only.split(","))
        tasks = [t for t in tasks if t.id in keep]
    if not tasks:
        sys.exit(f"no tasks for wave {a.wave}")
    exe = opencode_exe()
    n = a.max_workers or len(tasks)
    print(f"wave={a.wave} tasks={[t.id for t in tasks]} parallel={n} exe={exe}", flush=True)
    if a.dry_run:
        return 0

    t0 = time.time()
    results = []
    with ThreadPoolExecutor(max_workers=n) as ex:
        futs = {ex.submit(run_task, t, exe): t for t in tasks}
        for f in as_completed(futs):
            try:
                results.append(f.result())
            except Exception as e:  # noqa: BLE001
                results.append({"id": futs[f].id, "ok": False, "error": repr(e)})
    wall = round(time.time() - t0, 1)
    summary = {"wave": a.wave, "started": dt.datetime.fromtimestamp(t0).isoformat(timespec="seconds"),
               "wall_seconds": wall, "parallel": n,
               "sum_worker_seconds": round(sum(r.get("seconds_total", 0) for r in results), 1),
               "results": sorted(results, key=lambda r: r["id"])}
    out = LOGS / f"swarm_{a.wave}_summary.json"
    out.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, ensure_ascii=False))
    for r in summary["results"]:
        print(f"  {r['id']:<14} ok={r['ok']}  {r.get('seconds_total')}s")
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())

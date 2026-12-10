#!/usr/bin/env python3
"""Mechanically verify every fact in data/<worker>.json against the saved primary sources.

A *fact* is any JSON object with keys  key, source_url, excerpt  (and value or value_str).
A fact is VERIFIED iff
  1. source_url was fetched via scripts/fetch_source.py (recorded in data/sources/*.jsonl), and
  2. the whitespace-normalised excerpt occurs verbatim in the extracted text of that source, and
  3. (numeric facts) the number appears in the excerpt in some common rendering
     (0.8 -> 80 / 80%; 700000000 -> 7億 / 700,000,000; 1/1000 -> 1,000 ...).
Writes data/verified/<file>.json (facts annotated with "verified") and data/verification_report.json.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
FILES = ["jra.json", "lottery.json", "public_gamble.json", "gacha_a.json", "gacha_b.json",
         "fill_hoyo.json", "fill_fgo_ba.json", "fill_uma_gbf.json", "fill_sekai_gm.json", "fill_misc.json",
         "c_fgo_uma.json", "c_gbf_sekai.json", "c_ba_genshin.json", "c_misc2.json",
         "d_fgo.json", "d_uma.json", "d_ba.json"]
RATIO_KEYS = {"currency_per_pull"}


def norm_val(s: str) -> str:
    """Normalisation for number matching: keep separators so table cells do not merge."""
    s = unicodedata.normalize("NFKC", s).replace(",", "")
    return re.sub(r"\s+", " ", s)


def visible(r: str, ex: str) -> bool:
    """Number-boundary aware containment: '160' must not match inside '1600' (but '1.6' matches '1.600')."""
    if not r[:1].isdigit():
        return r in ex
    tail = r"0*(?!\d)" if "." in r else r"(?![\d])"
    return re.search(r"(?<!\d)(?<!\d\.)" + re.escape(r) + tail, ex) is not None


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("|", " ").replace(",", "")
    return re.sub(r"\s+", "", s)


def load_sources() -> dict[str, list[dict]]:
    by_url: dict[str, list[dict]] = {}
    for jl in (DATA / "sources").glob("*.jsonl"):
        for line in jl.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            r = json.loads(line)
            tp = ROOT / r["text_path"]
            r["_text"] = norm(tp.read_text(encoding="utf-8")) if tp.exists() else ""
            for u in {r["url"], r.get("final_url", r["url"])}:
                by_url.setdefault(u.rstrip("/"), []).append(r)
    return by_url


def renderings(v) -> list[str]:
    """Plausible textual renderings of a number (all NFKC-normalised, no whitespace)."""
    out: set[str] = set()
    if isinstance(v, bool) or v is None:
        return []
    if isinstance(v, str):
        m = re.fullmatch(r"\s*(\d[\d,]*)\s*/\s*(\d[\d,]*)\s*", v)
        if m:
            den = int(m.group(2).replace(",", ""))
            out |= {f"{den:,}", str(den)}
        return [o.replace(",", "") for o in out]
    x = float(v)
    if x == int(x):
        n = int(x)
        out |= {str(n), f"{n:,}"}
        for unit, name in ((10**8, "億"), (10**4, "万")):
            if n >= unit and n % (unit // 100 if unit == 10**8 else 1) == 0:
                q = n / unit
                out.add((f"{q:g}" + name))
                if n % unit:
                    out.add(f"{n // unit}{name}")
        if n >= 10**4:
            out.add(f"{n / 10**4:g}万")
    pct = x * 100
    for fmt in ("{:g}", "{:.1f}", "{:.2f}", "{:.3f}", "{:.0f}"):
        out.add(fmt.format(pct))
    out.add(f"{x:g}")
    if 0 < x < 1 and abs(x * 10 - round(x * 10)) < 1e-9:
        out.add(f"{round(x * 10)}割")
    if 0 < x < 1:
        inv = 1 / x
        if abs(inv - round(inv)) < 1e-6 * inv:
            out |= {f"{round(inv):,}", str(round(inv))}
    return [unicodedata.normalize("NFKC", o).replace(",", "") for o in out if o]


def iter_facts(obj, path="$"):
    if isinstance(obj, dict):
        if {"key", "source_url", "excerpt"} <= obj.keys():
            yield path, obj
        for k, v in obj.items():
            yield from iter_facts(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from iter_facts(v, f"{path}[{i}]")


def main() -> int:
    srcs = load_sources()
    (DATA / "verified").mkdir(exist_ok=True)
    report = {}
    for fn in FILES:
        p = DATA / fn
        if not p.exists():
            report[fn] = {"missing": True}
            continue
        doc = json.loads(p.read_text(encoding="utf-8"))
        units_ctx = {int(f["value"]) for _, f in iter_facts(doc) if f.get("key") == "units" and f.get("value")}
        n = ok = 0
        fails = []
        for path, f in iter_facts(doc):
            n += 1
            url = str(f.get("source_url", "")).rstrip("/")
            ex = norm(str(f.get("excerpt", "")))
            recs = srcs.get(url, [])
            why = None
            if not recs:
                why = "source_url not fetched via fetch_source.py"
            elif len(ex) < 3:
                why = "excerpt too short"
            elif not any(ex in r["_text"] for r in recs):
                why = "excerpt not found in saved source text"
            else:
                val = f.get("value_str") if f.get("value_str") not in (None, "") else f.get("value")
                rs = renderings(val)
                exv = norm_val(str(f.get("excerpt", "")))
                if rs and not any(visible(r, exv) for r in rs):
                    why = f"value {val!r} not visible in excerpt"
                    if f.get("key") in RATIO_KEYS and isinstance(val, (int, float)):
                        nums = [int(m) for m in re.findall(r"\d+", exv)]
                        hit = [(a, b) for a in nums for b in nums if b and a != b and a == val * b]
                        if hit:
                            why = None
                            f["verify_note"] = f"derived ratio: {hit[0][0]}/{hit[0][1]}"
                    # derived per-unit counts: excerpt shows the national total "(N本)" = value x units
                    if f.get("key") in ("count_per_unit", "tickets_per_unit") and units_ctx:
                        nums = [int(m) for m in re.findall(r"\d+", exv)]
                        if any(n == val * u for n in nums for u in units_ctx) or (
                                f["key"] == "tickets_per_unit" and f"{int(val) // 10**4}万" in ex):
                            why = None
                            f["verify_note"] = "derived: national total / units"
            f["verified"] = why is None
            if why:
                f["verify_note"] = why
                fails.append({"path": path, "key": f.get("key"), "value": f.get("value", f.get("value_str")),
                              "why": why, "excerpt": f.get("excerpt", "")[:120]})
            else:
                ok += 1
                r0 = next(r for r in recs if ex in r["_text"])
                f["sha256"] = r0["sha256"]
                f["local_path"] = r0["local_path"]
                f["fetched_at"] = r0["fetched_at"]
        (DATA / "verified" / fn).write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
        report[fn] = {"facts": n, "verified": ok, "failed": len(fails), "failures": fails}
        print(f"{fn:<20} facts={n:<4} verified={ok:<4} failed={len(fails)}")
    (DATA / "verification_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2),
                                                   encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Generate sources_list.md: every fetched primary source with URL, fetch date, local snapshot path,
SHA256 (re-computed now and compared with the fetch-time record) and the verified excerpts citing it."""
from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
WORKER_TITLE = {"jra": "JRA（中央競馬）", "lottery": "宝くじ", "public": "公営競技・スポーツくじ",
                "gacha_a": "ソシャゲ ガチャ（前半）", "gacha_b": "ソシャゲ ガチャ（後半）",
                "fill_hoyo": "ガチャ補完: HoYoverse", "fill_fgo_ba": "ガチャ補完: FGO/ブルアカ",
                "fill_uma_gbf": "ガチャ補完: ウマ娘/グラブル", "fill_sekai_gm": "ガチャ補完: プロセカ/学マス",
                "fill_misc": "ガチャ補完: その他"}


def iter_facts(obj):
    if isinstance(obj, dict):
        if {"key", "source_url", "excerpt"} <= obj.keys():
            yield obj
        for v in obj.values():
            yield from iter_facts(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from iter_facts(v)


def main() -> None:
    cites = defaultdict(list)
    for p in sorted((DATA / "verified").glob("*.json")):
        for f in iter_facts(json.loads(p.read_text(encoding="utf-8"))):
            if f.get("verified"):
                cites[f["source_url"].rstrip("/")].append((p.name, f["key"], f.get("value", f.get("value_str")),
                                                           f["excerpt"]))
    lines = ["# sources_list — 一次資料一覧", "",
             "すべての数値は以下の一次資料（または明示した公開統計・ストア掲載）から `scripts/fetch_source.py` で取得し、",
             "原本を `raw/`（HTML）・`pdfs/`（PDF）にバイト単位で保存した。SHA256 は保存ファイルのハッシュ（本ファイル生成時に再計算し取得時の記録と照合済み）。",
             "抜粋は `scripts/verify_data.py` が保存テキストとの完全一致を機械照合した「検証済みファクト」のみ掲載。",
             "※ `raw/`・`pdfs/` は第三者著作物のため公開リモートには push しない（別コミット）。", ""]
    n_src = n_cited = mismatch = superseded = 0
    for jl in sorted((DATA / "sources").glob("*.jsonl")):
        worker = jl.stem
        recs = [json.loads(x) for x in jl.read_text(encoding="utf-8").splitlines() if x.strip()]
        lines += [f"## {WORKER_TITLE.get(worker, worker)}（worker: `{worker}`）", ""]
        # same (url, content) fetched twice: keep the record whose saved file still holds that content
        best: dict = {}
        for r in recs:
            key = (r["url"], r["sha256"])
            lp0 = ROOT / r["local_path"]
            intact = lp0.exists() and hashlib.sha256(lp0.read_bytes()).hexdigest() == r["sha256"]
            if key not in best or (intact and not best[key][1]):
                best[key] = (r, intact)
        keep = {id(v[0]) for v in best.values()}
        for r in recs:
            if id(r) not in keep:
                continue
            n_src += 1
            lp = ROOT / r["local_path"]
            now = hashlib.sha256(lp.read_bytes()).hexdigest() if lp.exists() else "MISSING"
            c = cites.get(r["url"].rstrip("/"), [])
            # a later fetch in the same worker may have re-used the same local path (exploratory "try" files)
            later = [x for x in recs[recs.index(r) + 1:] if x["local_path"] == r["local_path"]]
            if now == r["sha256"]:
                ok = "一致"
            elif later and any(x["sha256"] == now for x in later) and not c:
                ok = f"上書き済み（後続の取得で同一パスに保存、現在 {now[:16]}…）"
                superseded += 1
            else:
                ok = f"**不一致（現在 {now}）**"
                mismatch += 1
            n_cited += bool(c)
            lines.append(f"- **URL**: {r['url']}")
            lines.append(f"  - 取得日時: {r['fetched_at']} / HTTP {r['http_status']} / {r['bytes']:,} bytes")
            lines.append(f"  - 保存: `{r['local_path']}`  SHA256: `{r['sha256']}`（再計算: {ok}）")
            if c:
                lines.append(f"  - 検証済み抜粋（{len(c)}件）:")
                for fn, k, v, ex in c[:12]:
                    ex1 = ex.replace("\n", " ").strip()[:150]
                    lines.append(f"    - `{k}` = {v} ← 「{ex1}」")
                if len(c) > 12:
                    lines.append(f"    - …ほか {len(c) - 12} 件（data/verified/{c[0][0]} 参照）")
            else:
                lines.append("  - （数値の根拠としては未使用：探索・参照用）")
            lines.append("")
    rep = json.loads((DATA / "verification_report.json").read_text(encoding="utf-8"))
    lines += ["## 検証サマリ", "", "| ファイル | ファクト数 | 検証済み | 不合格（不採用） |", "|---|---:|---:|---:|"]
    for fn, v in rep.items():
        if "facts" in v:
            lines.append(f"| {fn} | {v['facts']} | {v['verified']} | {v['failed']} |")
    lines += ["", f"一次資料 {n_src} 件（うち数値の根拠として引用 {n_cited} 件）、SHA256 不一致 {mismatch} 件（探索用ファイルの同一パス上書き {superseded} 件は別計上・数値根拠には未使用）。", ""]
    params = json.loads((DATA / "model_params.json").read_text(encoding="utf-8"))
    lines += ["## 除外項目（推測で補完せず除外したもの）", ""]
    for e in params.get("excluded", []):
        lines.append(f"- {e['item']}: {e['reason']}")
    for fn in sorted((DATA / "verified").glob("*.json")):
        d = json.loads(fn.read_text(encoding="utf-8"))
        for e in d.get("excluded", []) or []:
            lines.append(f"- [{fn.stem}] {e.get('item', '')}: {e.get('reason', '')}")
    (ROOT / "sources_list.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"sources={n_src} cited={n_cited} sha_mismatch={mismatch} superseded={superseded}")


if __name__ == "__main__":
    main()

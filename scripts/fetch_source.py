#!/usr/bin/env python3
"""Download a primary source, store it byte-exact, record SHA256, and extract text.

Usage (workers MUST fetch every primary source through this script):
    python scripts/fetch_source.py --worker jra --url https://www.jra.go.jp/kouza/baken/index.html \
        --out raw/jra/jra_baken_index.html

Effects
  * Saves the response body byte-for-byte to --out (HTML -> raw/..., PDF -> pdfs/...).
  * Extracts plain text to raw/_text/<worker>/<basename>.txt (used by verify_data.py
    to check that every "excerpt" in data/*.json really occurs in a fetched source).
  * Appends one JSON line to data/sources/<worker>.jsonl (per-worker file => no write races).
  * Prints the extracted text (truncated) so the calling agent can read it.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import html
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
JST = dt.timezone(dt.timedelta(hours=9))


class _TextExtractor(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "template"}
    BLOCK = {"p", "div", "br", "tr", "li", "h1", "h2", "h3", "h4", "h5", "h6",
             "table", "section", "article", "dt", "dd", "th", "td", "caption"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self._skip += 1
        elif tag in self.BLOCK:
            self.parts.append("\n")
        if tag in ("td", "th"):
            self.parts.append(" | ")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self._skip:
            self._skip -= 1
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self._skip:
            self.parts.append(data)


def _decode_html(body: bytes, header_charset: str | None) -> str:
    cands = []
    if header_charset:
        cands.append(header_charset)
    m = re.search(rb'charset=["\']?([A-Za-z0-9_\-]+)', body[:4096])
    if m:
        cands.append(m.group(1).decode("ascii", "ignore"))
    cands += ["utf-8", "cp932", "euc_jp"]
    for enc in cands:
        if enc.lower().replace("-", "_") in ("shift_jis", "sjis", "x_sjis", "windows_31j"):
            enc = "cp932"
        try:
            return body.decode(enc)
        except (LookupError, UnicodeDecodeError):
            continue
    return body.decode("utf-8", "replace")


def html_to_text(body: bytes, charset: str | None) -> str:
    p = _TextExtractor()
    p.feed(_decode_html(body, charset))
    txt = html.unescape("".join(p.parts))
    txt = re.sub(r"[ \t　\xa0]+", " ", txt)
    txt = re.sub(r"\n\s*\n+", "\n", txt)
    return txt.strip()


def pdf_to_text(path: Path) -> str:
    try:
        import pypdf
    except ImportError:
        return "[pypdf not installed]"
    out = []
    reader = pypdf.PdfReader(str(path))
    for i, page in enumerate(reader.pages):
        try:
            out.append(f"--- page {i + 1} ---\n" + (page.extract_text() or ""))
        except Exception as e:  # noqa: BLE001
            out.append(f"--- page {i + 1} --- [extract error {e}]")
    return "\n".join(out)


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker", required=True, help="worker id, e.g. jra / lottery / gacha_a")
    ap.add_argument("--url", required=True)
    ap.add_argument("--out", required=True, help="path under raw/ (html) or pdfs/ (pdf)")
    ap.add_argument("--print-chars", type=int, default=12000)
    a = ap.parse_args()

    out = (ROOT / a.out).resolve()
    if not (str(out).startswith(str(ROOT / "raw")) or str(out).startswith(str(ROOT / "pdfs"))):
        print("ERROR: --out must be under raw/ or pdfs/", file=sys.stderr)
        return 2
    req = urllib.request.Request(a.url, headers={"User-Agent": UA, "Accept-Language": "ja,en;q=0.8"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            body = r.read()
            status = r.status
            ctype = r.headers.get("Content-Type", "")
            charset = r.headers.get_content_charset()
            final_url = r.geturl()
    except urllib.error.HTTPError as e:
        print(f"ERROR: HTTP {e.code} for {a.url}", file=sys.stderr)
        return 1
    except Exception as e:  # noqa: BLE001
        print(f"ERROR: {type(e).__name__}: {e} for {a.url}", file=sys.stderr)
        return 1

    is_pdf = body[:5] == b"%PDF-" or "pdf" in ctype.lower()
    if is_pdf and not str(out).startswith(str(ROOT / "pdfs")):
        out = ROOT / "pdfs" / a.worker / (out.stem + ".pdf")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(body)
    sha = hashlib.sha256(body).hexdigest()

    text = pdf_to_text(out) if is_pdf else html_to_text(body, charset)
    tdir = ROOT / "raw" / "_text" / a.worker
    tdir.mkdir(parents=True, exist_ok=True)
    tpath = tdir / (out.name + ".txt")
    tpath.write_text(text, encoding="utf-8")

    rec = {
        "worker": a.worker,
        "url": a.url,
        "final_url": final_url,
        "local_path": out.relative_to(ROOT).as_posix(),
        "text_path": tpath.relative_to(ROOT).as_posix(),
        "sha256": sha,
        "bytes": len(body),
        "content_type": ctype,
        "http_status": status,
        "fetched_at": dt.datetime.now(JST).isoformat(timespec="seconds"),
    }
    sdir = ROOT / "data" / "sources"
    sdir.mkdir(parents=True, exist_ok=True)
    with (sdir / f"{a.worker}.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(f"SAVED {rec['local_path']} sha256={sha} bytes={len(body)} text={rec['text_path']} ({len(text)} chars)")
    if len(text) < 200:
        print("WARNING: very little text extracted (JS-rendered page?). Try another official URL.")
    print("=" * 30 + " EXTRACTED TEXT " + "=" * 30)
    print(text[: a.print_chars])
    if len(text) > a.print_chars:
        print(f"... [truncated; read the full text file {rec['text_path']}]")
    return 0


if __name__ == "__main__":
    sys.exit(main())

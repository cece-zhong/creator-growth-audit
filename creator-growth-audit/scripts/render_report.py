#!/usr/bin/env python3
"""Render a self-contained dual wine-red bilingual HTML diagnosis report from audit JSON."""

import argparse
import base64
import json
import mimetypes
from pathlib import Path
from typing import Optional


def encode_covers(covers_dir: Optional[Path]) -> dict:
    if not covers_dir or not covers_dir.exists():
        return {}
    encoded = {}
    for p in sorted(covers_dir.iterdir()):
        if p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue
        mime = mimetypes.guess_type(p.name)[0] or "image/jpeg"
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        encoded[p.stem] = f"data:{mime};base64,{b64}"
    return encoded


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit_json", type=Path, help="Output JSON from audit_and_benchmark.py")
    parser.add_argument("--output", type=Path, required=True, help="Output HTML file path")
    parser.add_argument("--covers-dir", type=Path, help="Optional folder of cover images named <post_id>.jpg/png")
    parser.add_argument("--narrative", type=Path, help="Optional JSON with custom narrative conclusions")
    args = parser.parse_args()

    template_path = Path(__file__).resolve().parent.parent / "templates" / "report-template.html"
    template = template_path.read_text(encoding="utf-8")

    audit = json.loads(args.audit_json.read_text(encoding="utf-8"))
    narrative = json.loads(args.narrative.read_text(encoding="utf-8")) if args.narrative else {}
    covers = encode_covers(args.covers_dir)

    payload = {"audit": audit, "covers": covers, "narrative": narrative}
    safe_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = template.replace("__REPORT_DATA_JSON__", safe_json)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(html, encoding="utf-8")
    print(f"Rendered self-contained report: {args.output} ({args.output.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()

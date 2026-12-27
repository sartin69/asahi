"""Build outputs/dashboard/explorer.html: an offline, zoomable cluster explorer.

Needs analysis/outputs/explorer_data.json (run build_explorer_data.py first). Standard library only.
D3 v7 (ISC licence, analysis/vendor/) is inlined so the page works without internet.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def main():
    tpl = (HERE / "explorer_template.html").read_text(encoding="utf-8")
    data = json.loads((HERE / "outputs" / "explorer_data.json").read_text(encoding="utf-8"))
    d3 = (HERE / "vendor" / "d3.min.js").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = tpl.replace("/*D3*/", d3).replace("/*DATA*/", payload)
    out = ROOT / "outputs" / "dashboard" / "explorer.html"
    out.write_text(html, encoding="utf-8")
    print(out, round(len(html) / 1e6, 2), "MB")


if __name__ == "__main__":
    main()

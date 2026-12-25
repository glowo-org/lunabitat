"""The short questions with figures as pictures without keys, to go with short-sheet.py: run from the repository root,
    .venv/bin/python problems/briefs/tools/short-pictures.py <versions> <folder> <skill>…
One PNG per version and language of the sheet, the options numbered as there; formulas stay as their LaTeX."""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

sys.path.insert(0, "judge")
import shorts  # noqa: E402

n, out, skills = int(sys.argv[1]), Path(sys.argv[2]).resolve(), sys.argv[3:]
out.mkdir(parents=True, exist_ok=True)
browser = next(filter(None, map(shutil.which, ("google-chrome", "chromium", "chromium-browser", "brave-browser"))))
cache = tempfile.TemporaryDirectory()  # the browser leaves a cache behind for every picture: here, and gone at the end
for f in shorts.files(Path("shorts"), skills):
    q = shorts.load(f)
    vs = q["versions"]
    if not vs[0]["en"].get("figures"):
        continue
    at = sorted({round(i * (len(vs) - 1) / max(1, n - 1)) for i in range(n)}) if n > 1 else [0]
    for k, i in enumerate(at):
        for lang in ("en", "vi") if k == 0 else (("vi",) if k % 2 else ("en",)):
            page = vs[i][lang]
            show = lambda t: re.sub(shorts.FIGURE, lambda m: page["figures"][m[1]], escape(t, quote=False))  # noqa: E731
            body = f"<p>{q['id']} #{i} {lang}</p><div>{show(page['ask'])}</div><div class=o>" + "".join(f"<div><b>[{j}]</b> {show(o)}</div>" for j, o in enumerate(page.get("options", []))) + "</div>"
            name = f"{q['id'].replace('/', '--')}-{i}-{lang}"
            (out / f"{name}.html").write_text(f"<!doctype html><meta charset=utf-8><style>body{{font:16px sans-serif;margin:16px}}.o{{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:14px}}</style>{body}")
            subprocess.run([browser, "--headless=new", "--disable-gpu", f"--screenshot={out / name}.png", "--window-size=900,1000", f"file://{out / name}.html"], check=True, capture_output=True, env={**os.environ, "XDG_CACHE_HOME": cache.name})
            (out / f"{name}.html").unlink()
            print(out / f"{name}.png")

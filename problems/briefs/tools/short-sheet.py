"""A sheet of short questions without keys, for whoever answers them blind: run from the repository root,
    .venv/bin/python problems/briefs/tools/short-sheet.py <versions> <skill>… > sheet.md
Versions are spread over those there are; English and Vietnamese take turns, the first version has both."""
import sys
from pathlib import Path

sys.path.insert(0, "judge")
import shorts  # noqa: E402

n, skills = int(sys.argv[1]), sys.argv[2:]
for f in shorts.files(Path("shorts"), skills):
    q = shorts.load(f)
    vs = q["versions"]
    at = sorted({round(i * (len(vs) - 1) / max(1, n - 1)) for i in range(n)}) if n > 1 else [0]
    for k, i in enumerate(at):
        for lang in ("en", "vi") if k == 0 else (("vi",) if k % 2 else ("en",)):
            page = vs[i][lang]
            print(f"## {q['id']} #{i} {lang}\n\n({q['kind']}, about {q['seconds']} s{', needs also ' + ', '.join(q['also']) if q['also'] else ''})\n\n{page['ask']}\n")
            for j, o in enumerate(page.get("options", [])):
                print(f"- [{j}] {o}")
            print()

"""The overview and the briefs of a multi-step problem, without the pages after, for whoever solves it blind:
    .venv/bin/python problems/briefs/tools/brief-sheet.py <slug> <variant>… > sheet.md      (from the repository root)"""
import json, re, subprocess, sys
slug, vs = sys.argv[1], sys.argv[2:]
over = re.sub(r'(?s)^---.*?---\n', '', open(f'problems/{slug}/problem.md').read(), count=1)
print(f'# {slug}: the overview\n\n{over}')
cut = lambda t: re.sub(r'(?s)<!-- hints -->.*?<!-- /hints -->\n*', '', t)
for v in vs:
    j = json.loads(subprocess.run(['.venv/bin/python', 'judge/judge.py', 'page', slug, '--variant', v], capture_output=True, text=True).stdout)
    for c in j['checkpoints']:
        print(f"\n\n# Variant {v}, checkpoint {c['index']}: {c['title']}\n\n{cut(c['statement'])}\n\nThe form: " + '; '.join(f"{f.get('name', '')}: {f.get('label', '')}" for f in c.get('fields') or []))

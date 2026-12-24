"""Words and figures of every page of a multi-step problem, before and now, run from the repository root:
    python3 problems/briefs/tools/count-steps.py <slug> [git ref of the pages before, default origin/main]"""
import re
import subprocess
import sys
from pathlib import Path


def body(text: str) -> str:
    return re.sub(r"(?s)^---.*?---\n", "", text, count=1)


def words(text: str) -> int:
    b = re.sub(r"(?s)<!-- hints -->.*?<!-- /hints -->", "", body(text))
    b = re.sub(r"\]\(concept:[^)]*\)", "]", re.sub(r"(?s)!\[.*?\]\(figure:[^)]*\)", "", b))
    b = re.sub(r"(?s)```.*?```", "", b)
    # of an if/else, the longer branch: the learner sees one
    longer = lambda m: max(m[1], m[2], key=lambda x: len(x.split()))  # noqa: E731
    b = re.sub(r"(?s)\{%-? if [^%]*%\}((?:(?!\{%-? if ).)*?)\{%-? else -?%\}((?:(?!\{%-? if ).)*?)\{%-? endif -?%\}", longer, b)
    return len(re.sub(r"(?s)\{%.*?%\}", " ", b).split())


slug, ref = sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "origin/main"
folder, total = Path("problems") / slug, [0, 0, 0, 0]
for f in [folder / "problem.md", *sorted(folder.glob("checkpoints/*/checkpoint.md")), *sorted(folder.glob("checkpoints/*/after.md"))]:
    old, new = subprocess.run(["git", "show", f"{ref}:{f}"], capture_output=True, text=True).stdout, f.read_text(encoding="utf8")
    row = [words(old), words(new), old.count("](figure:"), new.count("](figure:")]
    total = [a + b for a, b in zip(total, row)]
    print(f"{str(f.relative_to(folder)):48} words {row[0]:5} -> {row[1]:5} ({row[1] / max(1, row[0]):.0%})   figures {row[2]} -> {row[3]}")
print(f"{'all':48} words {total[0]:5} -> {total[1]:5} ({total[1] / max(1, total[0]):.0%})   figures {total[2]} -> {total[3]}")

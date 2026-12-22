"""Words of a statement without its captions and code blocks, against the one on main: count.py <slug>
(run from the repository root; the statement on main is `<slug>.main.md` beside this file)"""
import pathlib, re, sys
def words(t):
    b = re.sub(r"(?s)^---.*?---\n", "", t, count=1)
    b = re.sub(r"(?s)!\[.*?\]\(figure:[^)]*\)", "", b)
    b = re.sub(r"\]\(concept:[^)]*\)", "]", b)
    return len(re.sub(r"(?s)```.*?```", "", b).split())
s = sys.argv[1]
was = words((pathlib.Path(__file__).parent / f"{s}.main.md").read_text())
now = pathlib.Path(f"problems/{s}/problem.md").read_text()
print(f"{s}: {words(now)} words, {was} on main, {words(now) / was:.2f} times; {len(re.findall(r'\]\(figure:', now))} figures")

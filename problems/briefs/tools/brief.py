"""Prompts for agents come from the approved texts of this folder, and the table that says what to open
before which job stays true. (W-030: after a compaction, prompts were written anew from memory.)

    python3 problems/briefs/tools/brief.py fill <approved.md>[,<approved.md>…] <out.md> [--add extra.md] [name=value …]
        writes a prompt: the approved texts word for word, {name} filled in, then what is added for this job
    python3 problems/briefs/tools/brief.py check <prompt.md>
        what the prompt changes, drops or adds against the approved texts it names; exit 1 when a line of them is missing
    python3 problems/briefs/tools/brief.py map
        exit 1 when a guide, prompt or tool is not named where one looks for it, or a named file is gone
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
BRIEFS = ROOT / "problems/briefs"
MARK = "**Added for this job** (not part of the approved text):"
TABLE = "docs/project/PROJECT.md"  # loaded by every session and after every compaction (CLAUDE.md imports it)
HEAD = "## Trước khi làm, mở file này"


def filled(names: list[str], values: dict[str, str]) -> str:
    text = "\n\n".join((BRIEFS / n).read_text(encoding="utf8").strip() for n in names)
    for k, v in values.items():
        text = text.replace("{" + k + "}", v)
    return text


def fill(names: str, out: str, *rest: str) -> int:
    add, values = None, {}
    rest = list(rest)
    while rest:
        a = rest.pop(0)
        if a == "--add":
            add = pathlib.Path(rest.pop(0)).read_text(encoding="utf8").strip()
        else:
            k, v = a.split("=", 1)
            values[k] = v
    files = names.split(",")
    text = filled(files, values)
    head = f"<!-- approved: {json.dumps({'files': files, 'values': values}, ensure_ascii=False)} -->"
    pathlib.Path(out).write_text(head + "\n" + text + (f"\n\n{MARK}\n\n{add}" if add else "") + "\n", encoding="utf8")
    left = sorted(set(re.findall(r"\{[a-z_]+\}", text)))
    print(f"{out}: from {names}" + (f"; still to fill in: {', '.join(left)}" if left else ""))
    return check(out)


def check(prompt: str) -> int:
    text = pathlib.Path(prompt).read_text(encoding="utf8")
    m = re.match(r"<!-- approved: (\{.*\}) -->\n", text)
    if not m:
        print(f"{prompt}: names no approved text. Make it with `brief.py fill`; the list is in problems/briefs/README.md")
        return 1
    source = json.loads(m.group(1))
    want = [l.strip() for l in filled(source["files"], source["values"]).splitlines() if l.strip()]
    have = [l.strip() for l in text[m.end():].splitlines() if l.strip()]
    gone, new = [l for l in want if l not in set(have)], [l for l in have if l not in set(want) and l != MARK]
    print(f"{prompt}: {len(want) - len(gone)} of {len(want)} approved lines kept, {len(new)} added")
    for l in gone:
        print("  missing or changed:", l[:200])
    for l in new:
        print("  added:", l[:200])
    return 1 if gone else 0


def tracked(*patterns: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard", *patterns], cwd=ROOT, capture_output=True, text=True, check=True)
    return [f for f in out.stdout.splitlines() if (ROOT / f).is_file()]


def map_() -> int:
    page = (ROOT / TABLE).read_text(encoding="utf8")
    if HEAD not in page:
        print(f"{TABLE} has no section `{HEAD}`")
        return 1
    table = page.split(HEAD, 1)[1].split("\n## ", 1)[0]
    named = set(re.findall(r"`([^`\s]+)`", table))
    errors = [f"the table names {p}, which is not there" for p in sorted(named) if "/" in p and "<" not in p and not p.startswith("data/") and not (ROOT / p).exists()]
    covered = lambda f: f in named or any(p.endswith("/") and f.startswith(p) for p in named)
    # guides: every page of the repository that is no problem page and no item of docs/project
    for f in tracked("*.md"):
        parts = f.split("/")
        if parts[0] == "problems" and len(parts) > 2 and parts[1] not in ("briefs", "syllabus"):
            continue
        if f.startswith("docs/project/") and not f.startswith("docs/project/reference/") or f.startswith("problems/briefs/") and f != "problems/briefs/README.md":
            continue
        if not covered(f):
            errors.append(f"{f} is a guide that the table does not name: say before which job it is read")
    # prompts and tools: named in the README of their folder, or where the repository is described
    readme = (BRIEFS / "README.md").read_text(encoding="utf8")
    wide = readme + page + "".join((ROOT / f).read_text(encoding="utf8") for f in ("CLAUDE.md", "README.md", "DEPLOY.md", "shorts/README.md", "concepts/README.md", "problems/AUTHORING.md"))
    for f in tracked("problems/briefs/*.md"):
        if f != "problems/briefs/README.md" and f"`{pathlib.Path(f).name}`" not in readme:
            errors.append(f"{f} is a prompt that problems/briefs/README.md does not name")
    for f in tracked("problems/briefs/tools/*", "web/scripts/*"):
        if pathlib.Path(f).name not in wide:
            errors.append(f"{f} is a tool that no guide names")
    for name in re.findall(r"`([a-z0-9-]+\.md)`", readme):
        if not (BRIEFS / name).is_file():
            errors.append(f"problems/briefs/README.md names {name}, which is not there")
    print("\n".join(errors) or f"the table and the prompts are complete: {len(named)} places named")
    return 1 if errors else 0


if __name__ == "__main__":
    commands = {"fill": fill, "check": check, "map": map_}
    if len(sys.argv) < 2 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    sys.exit(commands[sys.argv[1]](*sys.argv[2:]))

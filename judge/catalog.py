"""What the problem bank holds (D-013): a one-line-per-problem catalog, and a coverage map of the
syllabus (problems/syllabus/: one file per subject and path.md, D-025, D-027), the learning maps and
the one skill vocabulary that problems declare, with each skill's prerequisites.

    judge.py catalog               slug, subject, rating, skills and gist of every problem
    judge.py coverage [subject…]   per subject, stage, block and skill: how many problems, at which ratings, which ones
    judge.py verify                also fails when a problem lacks a subject, a gist or skills, uses a skill not in the
                                   syllabus, or the syllabus itself is broken (problems/SYLLABUS.md says what it must hold to)

All of it reads only frontmatter and the syllabus, so it stays small and fast however big the bank grows.
"""

from __future__ import annotations

import re
from pathlib import Path

# The subjects in the order everything shows them (D-025): destinations, foundations, Bits & Bobs.
# The web has the same list, with the names it shows (web/src/lib/subjects.ts).
BITS = "bits-and-bobs"
SUBJECTS = ("cv", "rl", "generative", "linalg", "calculus", "probability", "signals", "ml", "deep-learning", "language-models", BITS)
WAY = "path.md"  # in the folder of the syllabus: the order of the core stages, across the subjects

TITLE = re.compile(r"^# (.+?) \(`([a-z0-9-]+)`\)\s*$")
STAGE = re.compile(r"^## (\d+) — (.+?)\s*$")
BLOCK = re.compile(r"^### ([a-z0-9-]+) — (.+?)\s*$")
META = re.compile(r"^(kind|serves|aim|needs|goal|read|train|gate): (.+)$")
SKILL = re.compile(r"^- ([a-z0-9-]+): (.+?)(?: · after: ([a-z0-9-]+(?:, [a-z0-9-]+)*))?$")
STAGE_KINDS = ("core", "deep", "niche", "crossing")
BLOCK_SKILLS = (3, 6)  # a gate has one checkpoint for each, so a block stays small; a group of Bits & Bobs has any number
SHOWN_SLUGS = 6  # coverage lists at most this many problems per skill, then "+N"


def subject_files(folder: Path) -> list[Path]:
    """The subject files of the syllabus in the order of SUBJECTS; one not named there comes last."""
    files = sorted(f for f in folder.glob("*.md") if f.name != WAY) if folder.is_dir() else []
    return sorted(files, key=lambda f: SUBJECTS.index(f.stem) if f.stem in SUBJECTS else len(SUBJECTS))


def load_syllabus(folder: Path) -> tuple[dict, list[str]]:
    """The learning maps, and what is wrong with them:
        subjects  [{id, title, kind: destination | foundation | extra, serves, aim}]
        stages    [{id: "cv/1", subject, n, title, kind, needs: [stage ids], goal, read}]
        blocks    [{id, subject, stage: a stage's id, or None in Bits & Bobs, title, goal, train, gate,
                    skills: {id: {text, after: [skill ids]}}}]
        way       the core stages in the order to take them: [[the stages of a step], …], from path.md
    All in file order, the subjects in the order of SUBJECTS."""
    syllabus: dict[str, list] = {"subjects": [], "stages": [], "blocks": [], "way": []}
    errors: list[str] = []
    files = subject_files(folder)
    for path in files:
        _read_subject(path, syllabus, errors)
    for s in syllabus["stages"]:
        s["needs"] = [] if s["needs"] in (None, "none") else [x.strip() for x in s["needs"].split(",")]
    _check_stages(syllabus, errors)
    _check_blocks(syllabus, errors)
    if files:
        syllabus["way"] = _read_way(folder / WAY, syllabus["stages"], errors)
    for kind in ("subjects", "stages", "blocks"):
        for x in syllabus[kind]:
            del x["where"]
    return syllabus, errors


def _read_subject(path: Path, syllabus: dict, errors: list[str]) -> None:
    subject = {"id": path.stem, "title": path.stem, "kind": "extra" if path.stem == BITS else None,
               "serves": None, "aim": None, "where": path.name}
    syllabus["subjects"].append(subject)
    stage = block = None
    seen = {s: b["id"] for b in syllabus["blocks"] for s in b["skills"]}
    titled = False
    for n, line in enumerate(path.read_text(encoding="utf8").splitlines(), 1):
        where = f"{path.name}:{n}"
        if line.startswith("# ") and not titled:
            titled = True
            if (m := TITLE.match(line)) and m[2] == path.stem:
                subject["title"] = m[1]
            else:
                errors.append(f"{where}: the first line reads `# Title (`{path.stem}`)`")
        elif line.startswith("## "):
            m, block = STAGE.match(line), None
            if path.stem == BITS:
                errors.append(f"{where}: Bits & Bobs has no stages, only groups: `### group-id — Title`")
            elif not m:
                errors.append(f"{where}: a stage line reads `## 1 — Title`")
            else:
                if int(m[1]) != (stage["n"] if stage else 0) + 1:
                    errors.append(f"{where}: the stages of a subject are numbered 1, 2, 3, …")
                stage = {"id": f"{path.stem}/{m[1]}", "subject": path.stem, "n": int(m[1]), "title": m[2],
                         "kind": None, "needs": None, "goal": None, "read": None, "where": where}
                syllabus["stages"].append(stage)
        elif line.startswith("### "):
            m, block = BLOCK.match(line), None
            if not m:
                errors.append(f"{where}: a block line reads `### block-id — Title`")
            elif not stage and path.stem != BITS:
                errors.append(f"{where}: block {m[1]} stands before the first stage (`## 1 — Title`)")
            else:
                if any(b["id"] == m[1] for b in syllabus["blocks"]):
                    errors.append(f"{where}: block {m[1]} is listed twice")
                block = {"id": m[1], "subject": path.stem, "stage": stage and stage["id"], "title": m[2],
                         "goal": None, "train": None, "gate": None, "skills": {}, "where": where}
                syllabus["blocks"].append(block)
        elif line.startswith("- "):
            m = SKILL.match(line)
            if not m:
                errors.append(f"{where}: a skill line reads `- skill-id: what it is · after: a, b`")
            elif not block:
                errors.append(f"{where}: skill {m[1]} stands outside a block")
            else:
                if m[1] in seen:
                    errors.append(f"{where}: skill {m[1]} is already in block {seen[m[1]]}")
                seen[m[1]] = block["id"]
                block["skills"][m[1]] = {"text": m[2], "after": m[3].split(", ") if m[3] else []}
                if "after:" in m[2]:
                    errors.append(f"{where}: prerequisites read ` · after: a, b` at the end of the skill line")
        elif m := META.match(line):
            owner = block or stage or subject
            if m[1] not in owner or (owner is subject and path.stem == BITS):
                errors.append(f"{where}: `{m[1]}:` does not belong to a {'block' if block else 'stage' if stage else 'subject'}"
                              + (" of Bits & Bobs" if path.stem == BITS and not block else ""))
                continue
            if block and block["skills"]:
                errors.append(f"{where}: `{m[1]}:` belongs before the block's skills")
            owner[m[1]] = m[2].strip()
    if not titled:
        errors.append(f"{path.name}: the first line reads `# Title (`{path.stem}`)`")
    if path.stem != BITS:
        if subject["kind"] not in ("destination", "foundation"):
            errors.append(f"{path.name}: `kind: destination` or `kind: foundation` belongs under the title")
        for key in ("aim", "serves") if subject["kind"] == "foundation" else ("aim",):
            if not subject[key]:
                errors.append(f"{path.name}: no `{key}:` under the title")


def _check_stages(syllabus: dict, errors: list[str]) -> None:
    stages = {s["id"]: s for s in syllabus["stages"]}
    filled = {b["stage"] for b in syllabus["blocks"]}
    for s in syllabus["stages"]:
        for key in ("needs", "goal", "read"):
            if s[key] is None:
                errors.append(f"{s['where']}: stage {s['id']} has no `{key}:`" + (" (`none` if it needs none)" if key == "needs" else ""))
        if s["kind"] not in STAGE_KINDS:
            errors.append(f"{s['where']}: the `kind:` of stage {s['id']} is one of {', '.join(STAGE_KINDS)}")
        if s["id"] not in filled:
            errors.append(f"{s['where']}: stage {s['id']} has no block")
        for x in s["needs"]:
            if x not in stages:
                errors.append(f"{s['where']}: stage {s['id']} needs {x!r}, which is no stage")
    if cycle := _cycle({i: s["needs"] for i, s in stages.items()}):
        errors.append(f"the `needs:` of stages go round in a cycle: {' → '.join(cycle)}")


def _check_blocks(syllabus: dict, errors: list[str]) -> None:
    home = {s: b["subject"] for b in syllabus["blocks"] for s in b["skills"]}
    for b in syllabus["blocks"]:
        for key in ("goal", "train"):
            if not b[key]:
                errors.append(f"{b['where']}: block {b['id']} has no `{key}:`")
        low, high = BLOCK_SKILLS
        if b["subject"] == BITS:
            if b["gate"]:
                errors.append(f"{b['where']}: the groups of Bits & Bobs have no gate (D-030)")
            if not b["skills"]:
                errors.append(f"{b['where']}: group {b['id']} has no skill")
        elif not low <= len(b["skills"]) <= high:
            errors.append(f"{b['where']}: block {b['id']} has {_n(len(b['skills']), 'skill')}; a block has {low} to {high}")
        for s, info in b["skills"].items():
            for a in info["after"]:
                if a not in home:
                    errors.append(f"skill {s}: prerequisite {a!r} is not a skill of the syllabus")
                elif home[a] == BITS and b["subject"] != BITS:
                    errors.append(f"skill {s}: builds on {a} of Bits & Bobs; nothing on the maps may need what is there for the taking")
    if cycle := _cycle({s: i["after"] for s, i in all_skills(syllabus).items()}):
        errors.append(f"prerequisites go round in a cycle: {' → '.join(cycle)}")


def _read_way(path: Path, stages: list[dict], errors: list[str]) -> list[list[str]]:
    """The way of path.md: the rows of its table with the columns `Step` and `Stages`, whose cells name
    stages in backquotes, in the order to take them. It holds every core stage once, after those it needs."""
    if not path.is_file():
        errors.append(f"{path.name} is missing: the order of the core stages")
        return []
    way: list[list[str]] = []
    column = None
    for line in path.read_text(encoding="utf8").splitlines():
        if not line.startswith("|"):
            column = None
            continue
        cells = [c.strip() for c in line.strip()[1:].removesuffix("|").split("|")]
        if "Step" in cells and "Stages" in cells:
            column = cells.index("Stages")
        elif column is not None and column < len(cells) and (found := re.findall(r"`([a-z0-9-]+/\d+)`", cells[column])):
            way.append(found)
    known = {s["id"]: s for s in stages}
    done: set[str] = set()
    for x in (x for step in way for x in step):
        if x not in known:
            errors.append(f"{path.name}: the way names {x}, which is no stage")
            continue
        if x in done:
            errors.append(f"{path.name}: the way names {x} twice")
        if known[x]["kind"] != "core":
            errors.append(f"{path.name}: the way names {x}, a branch; it holds the core stages")
        if late := [y for y in known[x]["needs"] if y in known and y not in done]:
            errors.append(f"{path.name}: {x} comes before {', '.join(late)}, which it needs")
        done.add(x)
    if left := [s["id"] for s in stages if s["kind"] == "core" and s["id"] not in done]:
        errors.append(f"{path.name}: the table of the way (columns `Step` and `Stages`) leaves out {', '.join(left)}")
    return way


def all_skills(syllabus: dict) -> dict[str, dict]:
    return {s: info for b in syllabus["blocks"] for s, info in b["skills"].items()}


def _cycle(graph: dict[str, list[str]]) -> list[str] | None:
    """One cycle of a graph (what each thing builds on), as a path that comes back to its start, or None."""
    state: dict[str, int] = {}  # 1 on the current path, 2 done

    def visit(s: str, path: list[str]) -> list[str] | None:
        state[s] = 1
        for a in graph[s]:
            if a not in graph:
                continue
            if state.get(a) == 1:
                return path[path.index(a):] + [a]
            if state.get(a) is None and (c := visit(a, path + [a])):
                return c
        state[s] = 2
        return None

    for s in graph:
        if state.get(s) is None and (c := visit(s, [s])):
            return c
    return None


def skills_of(problem: dict) -> list[str]:
    s = problem.get("skills") or []
    return [s] if isinstance(s, str) else list(s)


YAML_INDICATORS = tuple("&*!|>%@`{?")


def unsafe_frontmatter(path: Path, name: str) -> list[str]:
    """Frontmatter lines that GitHub's YAML renderer rejects though the judge's own parser reads
    them: an unquoted value holding `: `, ending in `:`, or starting with a YAML indicator."""
    text = path.read_text(encoding="utf8")
    if not text.startswith("---\n"):
        return []
    out = []
    for n, line in enumerate(text[4:].partition("\n---\n")[0].splitlines(), 2):
        key, sep, value = line.partition(":")
        value = value.strip()
        if not sep or not value or value[0] in "\"'[":
            continue
        if ": " in value or value.endswith(":") or value.startswith(YAML_INDICATORS):
            out.append(f"{name}:{n}: quote the value of `{key.strip()}` with \"...\" so the frontmatter stays valid YAML (GitHub renders it)")
    return out


def wrapped_signature(statement: str, entry: str, name: str) -> list[str]:
    """A `def solve(` line whose parameters go on past the line: the web reads the signature from
    one line (signatureOf in web/src/lib/server/problems.ts), so the overview would show it cut off
    and the starter file would not compile."""
    out = []
    for n, line in enumerate(statement.splitlines(), 1):
        if f"def {entry}(" in line and ")" not in line.split(f"def {entry}(", 1)[1]:
            out.append(f"{name}: the `def {entry}(` signature (statement line {n}) must fit on one line; the web reads only that line")
    return out


def gates_of(syllabus: dict) -> set[str]:
    """The problems that check a whole block (F-010): they count for the block, not as practice of its skills."""
    return {b["gate"] for b in syllabus["blocks"] if b["gate"]}


def check(problems: list[dict], folder: Path, all_slugs: set[str] | None = None) -> list[str]:
    """Why each problem does not fit the catalog (no subject, no gist, no skills, a skill not in the syllabus),
    and what is wrong with the syllabus itself, including a block's gate that is no problem."""
    if not subject_files(folder):
        return []  # a problems folder without a syllabus (a test fixture) is not checked
    syllabus, errors = load_syllabus(folder)
    known = all_skills(syllabus)
    if all_slugs is not None:
        for b in syllabus["blocks"]:
            if b["gate"] and b["gate"] not in all_slugs:
                errors.append(f"{b['subject']}.md: the gate of block {b['id']}, {b['gate']!r}, is not a problem")
    subjects = {s["id"] for s in syllabus["subjects"]}
    for p in problems:
        if not p.get("subject"):
            errors.append(f"{p['slug']}: no `subject:` (a file of problems/syllabus/)")
        elif p["subject"] not in subjects:
            errors.append(f"{p['slug']}: subject {p['subject']!r} has no file in problems/syllabus/")
        if p.get("tier") is not None:
            errors.append(f"{p['slug']}: problems have no `tier:` any more (D-026)")
        if not str(p.get("gist") or "").strip():
            errors.append(f"{p['slug']}: no `gist:` (one line: what the problem computes)")
        if not str(p.get("composer") or "").strip():
            errors.append(f"{p['slug']}: no `composer:` (the model that wrote it, e.g. Fable 5.2)")
        skills = skills_of(p)
        if not skills:
            errors.append(f"{p['slug']}: no `skills:` (ids from problems/syllabus/)")
        for s in skills:
            if s not in known:
                errors.append(f"{p['slug']}: skill {s!r} is not in the syllabus (problems/syllabus/)")
    by_slug = {p["slug"]: p for p in problems}
    for b in syllabus["blocks"]:  # a gate checks each skill of its block in a checkpoint of its own (F-010): the roadmap reads them
        g = by_slug.get(b["gate"] or "")
        if not g:
            continue
        steps = [skills_of(c) for c in g.get("checkpoints") or []]
        if any(len(s) != 1 for s in steps) or sorted(s[0] for s in steps if s) != sorted(b["skills"]):
            errors.append(f"{g['slug']}: the gate of block {b['id']} needs one checkpoint per skill of the block, "
                          f"each with `skills: [<that skill>]` in its checkpoint.md (block: {', '.join(b['skills'])})")
    return errors


def _place(problem: dict) -> tuple:
    """Problems in the order of the subjects, then by rating."""
    subject = problem.get("subject") or ""
    return (SUBJECTS.index(subject) if subject in SUBJECTS else len(SUBJECTS), problem.get("rating", 0), problem["slug"])


def catalog(problems: list[dict]) -> str:
    """One line per problem, by subject then rating."""
    lines = [f"# Catalog: {len(problems)} problems (slug · subject · rating · skills · gist)", ""]
    for p in sorted(problems, key=_place):
        steps = f" · {len(p['checkpoints'])} checkpoints" if p.get("checkpoints") else ""
        lines.append(f"{p['slug']} · {p.get('subject') or '?'} · {p.get('rating', '?')}{steps} · "
                     f"{', '.join(skills_of(p)) or '-'} · {p.get('gist', '-')}")
    return "\n".join(lines)


def coverage(problems: list[dict], folder: Path, only: list[str] | None = None) -> str:
    """Per subject, stage and block of the syllabus (only the subjects asked for, if any), each skill with the
    problems that train it; a skill with none is a gap. A block shows its gate, or that it has none yet; a gate
    trains no skill (F-010)."""
    syllabus, _ = load_syllabus(folder)
    gates = gates_of(syllabus)
    by_skill: dict[str, list[dict]] = {}
    for p in problems:
        if p["slug"] in gates:
            continue
        for s in skills_of(p):
            by_skill.setdefault(s, []).append(p)
    known = all_skills(syllabus)
    width = max((len(s) for s in known), default=10)
    gaps = sum(1 for s in known if s not in by_skill)
    lines = [f"# Coverage: {_n(len(problems), 'problem')}, {_n(len(known), 'skill')}, {gaps} with no problem yet", "",
             "skill · problems · ratings · which (a `-` row is a gap)"]
    stages = {s["id"]: s for s in syllabus["stages"]}
    titles = {s["id"]: s["title"] for s in syllabus["subjects"]}
    subject = stage = None
    for b in syllabus["blocks"]:
        if only and b["subject"] not in only:
            continue
        if b["subject"] != subject:
            subject = b["subject"]
            lines += ["", f"# {subject} — {titles[subject]}"]
        if b["stage"] != stage:
            stage = b["stage"]
            if stage:
                lines += ["", f"## {stage} — {stages[stage]['title']} · {stages[stage]['kind']}"]
        slugs = {p["slug"] for s in b["skills"] for p in by_skill.get(s, [])}
        gate = f" · gate {b['gate'] or '-'}" if stage else ""
        lines += ["", f"### {b['id']} — {b['title']}: {_n(len(slugs), 'problem')}{gate}"]
        for s in b["skills"]:
            ps = sorted(by_skill.get(s, []), key=lambda p: p.get("rating", 0))
            if not ps:
                lines.append(f"{s:<{width}}  -")
                continue
            low, high = ps[0].get("rating", 0), ps[-1].get("rating", 0)
            shown = ", ".join(p["slug"] for p in ps[:SHOWN_SLUGS]) + (f" +{len(ps) - SHOWN_SLUGS}" if len(ps) > SHOWN_SLUGS else "")
            lines.append(f"{s:<{width}}  {len(ps):>2} · {low if low == high else f'{low}–{high}'} · {shown}")
    unknown = sorted(s for s in by_skill if s not in known)
    if unknown:
        lines += ["", f"Not in the syllabus: {', '.join(unknown)}"]
    return "\n".join(lines)


def _n(k: int, word: str) -> str:
    return f"{k} {word}{'' if k == 1 else 's'}"

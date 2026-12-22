"""Concepts (D-022, F-014): what a page assumes the learner knows, one short text each, opened in the
panel beside the page. Written once and linked from every page that needs it.

One file per concept, `concepts/<id>.py`:

    TITLE = {"en": "…", "vi": "…"}     its name, on the panel's tab
    ALSO = ["…", …]                    optional: what else people call it, in English, for the search
    TEXT = {"en": "…", "vi": "…"}      markdown with LaTeX; `![caption](figure:name)` on a line of its own
    COMPOSER = "Opus 5.6"              who wrote it; REVIEWER once someone checked it
    def figures(p, lang) -> dict       optional, drawings by name (judge/draw.py); p is {}

The summary of a skill, `shorts/<skill>/_summary.py`, is a concept too: its id is the skill, and
"See why" opens it. It has the same TITLE, TEXT and figures.

A page links a concept with `[the words it uses](concept:id)`, once, where the concept first appears; a
concept links others the same way. The words need not be the concept's title.

A problem never links a concept it teaches or tests: its own skills stay shut until it is solved, except
those it only uses, which another problem teaches: `assumes: [id, …]` in its problem.md opens them. What
would give its solution away (an algorithm that solves it) may be named, and goes into `after_ac: [id, …]`
of its problem.md: the link shows, and opens once the problem is accepted.

Which there are: `judge.py concept-catalog [words…] [--page slug]`; one in full: `judge.py concept <id>`. The bank is
searched in English only; Vietnamese is what the learner reads. How to write one: concepts/README.md.
"""
from __future__ import annotations

import importlib.util
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections.abc import Callable
from pathlib import Path

from shorts import FIGURE, LANGS, SUMMARY, words

LINK = re.compile(r"\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(concept:([^)\s]*)\)")
FIGURE_LINE = re.compile(r"(?m)^!\[(.*)\]\(figure:[^)]*\)$")
MAX_WORDS = {"concept": 150, "summary": 90}  # a formula counts as one, a figure as none


def files(root: Path, shorts: Path) -> list[tuple[str, Path]]:
    """Every concept as (id, file): the bank's own, then the skills' summaries."""
    own = [(f.stem, f) for f in sorted(root.glob("*.py")) if not f.name.startswith("_")]
    return own + [(f.parent.name, f) for f in sorted(shorts.glob(f"*/{SUMMARY}"))]


def links(*texts: str | None) -> list[str]:
    """The concepts that texts link, in order, repeats kept."""
    return [i for t in texts if t for i in LINK.findall(t)]


def _module(id: str, path: Path):
    spec = importlib.util.spec_from_file_location("concept_" + re.sub(r"\W", "_", id), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load(id: str, path: Path) -> dict:
    from draw import to_html

    mod = _module(id, path)
    draw = getattr(mod, "figures", None)
    out = {"id": id, "composer": getattr(mod, "COMPOSER", None), "reviewer": getattr(mod, "REVIEWER", None)}
    for lang in LANGS:
        out[lang] = {"title": mod.TITLE[lang], "text": mod.TEXT[lang].strip(),
                     "figures": {k: to_html(d) for k, d in draw({}, lang).items()} if draw else {}}
    return out


def bank(root: Path, shorts: Path) -> dict[str, dict]:
    """Every concept by id, as the web shows it. One that fails to load is left out; verify reports it."""
    out = {}
    for id, path in files(root, shorts):
        try:
            out[id] = load(id, path)
        except Exception as e:  # noqa: BLE001
            print(f"concepts: {id}: {type(e).__name__}: {e}", file=sys.stderr)
    return out


def first_sentence(text: str) -> str:
    """What a concept says first, which is what it is (concepts/README.md), without markup."""
    para = " ".join(text.strip().split("\n\n")[0].split())
    para = re.sub(r"\[([^\[\]]*)\]\(concept:[^)]*\)", r"\1", para).replace("**", "")
    return re.split(r"(?<=[.!?])\s", para, maxsplit=1)[0]


def names(id: str, mod) -> list[str]:
    """What a concept is called, in English: its id, its title, and the other names of `ALSO`."""
    return list(dict.fromkeys(_plain(n) for n in (id, mod.TITLE["en"], *getattr(mod, "ALSO", []))))


def _plain(text: str) -> str:
    """Lower case, one space between words, any dash a space: "Min–max" and "min-max" are one name."""
    return " ".join(re.sub(r"[-–—_/]", " ", text.lower()).split())


def _holds(text: str, words: str) -> bool:
    """Whether `text` has every one of `words`, each at the start of a word: "filter" finds "filtering"."""
    return all(re.search(r"(?<![a-z0-9])" + re.escape(w.removesuffix("s") if len(w) > 3 else w), text) for w in _plain(words).split())


class Bank:
    """The concepts as those who write pages look for them, in English (`judge.py concept-catalog`, `concept`)."""

    def __init__(self, root: Path, shorts: Path, pages: dict[str, set[str]], skills: dict[str, str]):
        """`pages`: the concepts each problem links. `skills`: the syllabus, id to its line."""
        self.all = dict(sorted((i, _module(i, f)) for i, f in files(root, shorts)))
        self.linking = {**pages, **{f"concept {i}": set(links(m.TEXT["en"])) for i, m in self.all.items()}}
        self.skills = skills

    def line(self, id: str) -> str:
        m = self.all[id]
        also = f" · also: {', '.join(m.ALSO)}" if getattr(m, "ALSO", None) else ""
        by = ", ".join(p for p, linked in self.linking.items() if id in linked) or "-"
        return f"{id} · {m.TITLE['en']}{also} · {first_sentence(m.TEXT['en'])} · linked by: {by}"

    def find(self, words: str) -> list[tuple[str, str]]:
        """The concepts that hold the words, as (id, where): by name first, then by skill, then by text."""
        out = []
        for rank, (where, text) in enumerate({
            "name": lambda i, m: names(i, m), "skill": lambda i, m: [_plain(self.skills.get(i, ""))],
            "text": lambda i, m: [_plain(m.TEXT["en"])],
        }.items()):
            out += [(i, where) for i, m in self.all.items() if i not in {o[0] for o in out} and any(_holds(t, words) for t in text(i, m))]
        return out

    def catalog(self) -> str:
        return "\n".join(self.line(i) for i in self.all)

    def search(self, queries: list[str], most: int = 5) -> str:
        """For each query its best concepts in full; the rest of the bank by id only, so that a query
        that missed does not hide what it was looking for."""
        out, shown = [], set()
        for q in queries:
            hits = self.find(q)
            out.append(f"{q}:" + ("" if hits else " no concept"))
            for i, where in hits[:most]:
                out.append(f"  [{where}] " + (f"{i} (above)" if i in shown else self.line(i)))
                shown.add(i)
            if more := [i for i, _ in hits[most:]]:
                out.append(f"  and in the text of: {', '.join(more)}")
        rest = [i for i in self.all if i not in shown]
        return "\n".join([*out, f"The others: {', '.join(rest)}" if rest else "That is every concept."])

    def named(self, slug: str, texts: list[str], own: set[str], taught: Callable[[str], str]) -> str:
        """What the pages of a problem have to do with the bank: the concepts they link, those they name
        without a link, and those that are a skill of the problem. A hint: a page links only the few its lesson
        needs. `taught`: the easiest other problem with a skill, as "slug rating", or "" when there is none."""
        linked = set(links(*texts))
        prose = _plain(re.sub(r"(?s)```.*?```", " ", "\n".join(texts)))
        out = [f"{slug} links: {', '.join(sorted(linked)) or 'nothing'}"]
        for i, m in self.all.items():
            said = [n for n in names(i, m) if re.search(rf"(?<![a-z0-9]){re.escape(n)}(?:s|es)?(?![a-z0-9])", prose)]
            if i in linked or not (said or i in own):
                continue
            by = taught(i)
            skill = "" if i not in own else " · a skill of this problem" + (": if it only uses it, a link goes with `assumes`" if by else " that no other teaches: no link")
            out.append(f"  {'names' if said else 'does not name'} {i}{' as ' + ', '.join(said) if said else ''}{f' · easiest with {by}' if by else ''}{skill}")
        if len(out) > 1:
            out.append("  Link only the few that the lesson needs.")
        return "\n".join(out)

    def read(self, id: str) -> str:
        """One concept in full, as English text."""
        m = self.all[id]
        text = FIGURE_LINE.sub(lambda f: f"[figure: {f[1]}]" if f[1] else "[figure or widget]", m.TEXT["en"].strip())
        return f"{self.line(id)}\n\n{text}"


def errors(id: str, path: Path, known: set[str]) -> list[str]:
    """What is wrong with one concept."""
    try:
        c = load(id, path)
    except Exception as e:  # noqa: BLE001
        return [f"{id}: {type(e).__name__}: {e}"]
    out = []
    summary = path.name == SUMMARY
    if not summary and not c["composer"]:
        out.append(f"{id}: no COMPOSER (the model that wrote it)")
    also = getattr(_module(id, path), "ALSO", [])
    if not isinstance(also, list) or any(not isinstance(a, str) or not a.isascii() or a != a.strip() or not a for a in also):
        out.append(f"{id}: ALSO is a list of other names, in English")
    limit = MAX_WORDS["summary" if summary else "concept"]
    for lang in LANGS:
        page, at = c[lang], f"{id} ({lang})"
        if not page["title"] or not page["text"]:
            out.append(f"{at}: no title or no text")
        # Vietnamese writes a word per syllable: more words for the same length
        if words(page["text"]) > limit * (1.4 if lang == "vi" else 1):
            out.append(f"{at}: {words(page['text'])} words, more than {limit}")
        named = FIGURE.findall(page["text"])
        out += [f"{at}: no figure {n}" for n in named if n not in page["figures"]]
        out += [f"{at}: figure {n} is drawn but not shown" + (": its line does not read as a figure (a caption holds no `]`)" if f"(figure:{n})" in page["text"] else "")
                for n in page["figures"] if n not in named]
        for n, svg in page["figures"].items():
            try:
                el = ET.fromstring(svg)
            except ET.ParseError as e:
                out.append(f"{at}: figure {n} is not well-formed: {e}")
                continue
            if lang != "en" and el.get("data-widget") and not json.loads(el.get("data-config")).get("labels"):
                out.append(f"{at}: the widget of figure {n} has English words: give it `labels`")
        out += link_errors(at, [page["text"]], known)
        if id in links(page["text"]):
            out.append(f"{at}: links itself")
    if sorted(links(c["en"]["text"])) != sorted(links(c["vi"]["text"])):
        out.append(f"{id}: the two languages link different concepts")
    return out


def link_errors(at: str, texts: list[str | None], known: set[str]) -> list[str]:
    """Links of one page: each to a concept there is, and each concept once."""
    found = links(*texts)
    return ([f"{at}: no concept {i or '(empty)'} in concepts/ or shorts/" for i in sorted({*found} - known)]
            + [f"{at}: links {i} {found.count(i)} times: only where it first appears" for i in sorted({i for i in found if found.count(i) > 1})])


def shared_names(all_: list[tuple[str, Path]], chosen: set[str]) -> list[str]:
    """Names that two concepts claim: one of them says what the other already says, or the name is too wide."""
    by: dict[str, list[str]] = {}
    for i, f in all_:
        try:
            for n in names(i, _module(i, f)):
                by.setdefault(n, []).append(i)
        except Exception:  # noqa: BLE001, S112 -- errors() reports a file that does not load
            continue
    return [f"{' and '.join(ids)} are both called {n!r}" for n, ids in by.items() if len(ids) > 1 and chosen & {*ids}]


def verify(root: Path, shorts: Path, only: list[str] = []) -> bool:
    all_ = files(root, shorts)
    ids = [i for i, _ in all_]
    bad = [f"{i}: two files with this id (concepts/ and shorts/)" for i in sorted({i for i in ids if ids.count(i) > 1})]
    bad += [f"{i}: no such concept" for i in only if i not in ids]
    chosen = [(i, f) for i, f in all_ if not only or i in only]
    bad += shared_names(all_, {i for i, _ in chosen})
    for i, f in chosen:
        bad += errors(i, f, set(ids))
    for e in bad:
        print(f"concepts: {e}")
    print(f"concepts: {len(chosen)} checked, {len(bad)} errors")
    return not bad

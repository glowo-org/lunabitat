"""Short questions (F-012): 10 to 30 seconds each, asked to keep a learnt skill from fading.

One file per question, `shorts/<skill>/<name>.py`; the folder is the skill it reviews. The file's
docstring says in one line what it asks. It sets:

    KIND = "choice"      one right option; also "multi" (tick every right one), "number" (type it),
                         "order" (put the steps in order), "line" (tap the line with the mistake)
    SECONDS = 15         about how long it takes someone who remembers (10 to 30)
    ALSO = ["dot-product"]       optional, other skills it needs: it is asked once all are learnt
    COMPOSER = "Opus 5.5"        who wrote it; REVIEWER once someone checked it
    COUNT = 12           optional, how many versions `make` draws
    SEED = "luma/pure-colour-order"    only in a question that was moved or renamed: the first name it had.
                         Its versions and the order of its options are drawn from the name, so with this
                         they stay as they were reviewed, and as the learner's answers were stored

    def make(rng) -> dict        optional, the numbers of one version (a numpy Generator)
    def check(p)                 required with make: asserts that the key is right and that no other
                                 option is, worked out another way than make does
    def figures(p, lang) -> dict optional, drawings by name (judge/draw.py), shown by `![](figure:name)`

    ASK = {"en": "…", "vi": "…"}  the question
    WHY = {"en": "…", "vi": "…"}  one or two sentences shown after the answer
    HINTS = [text, …]             one to three, opened one by one before the answer: the first says where
                                  to look, each next one gives away more, none gives the answer

and what its kind needs:

    choice   RIGHT = text, WRONG = [text, (text, slip), …]
    multi    RIGHT = [text, …], WRONG = [text, (text, slip), …]
    number   ANSWER = "name" (a parameter), SLIPS = [("name", slip), …]
    order    STEPS = [text, …] in the right order
    line     LINES = [text, …], BAD = the index of the wrong line, or the parameter holding it

`from shorts import mix` writes a combination such as `2 a_1 - a_2`.

`shorts/<skill>/_summary.py` is what "See why" opens after the answer: the skill in a few lines for somebody
who learnt it once. It is a concept like those of `concepts/`, in their format (judge/concepts.py). A
skill that has a concept of its name there needs no summary: "See why" opens that one.

A text is a string, or {"en": …, "vi": …} when it has words. Texts are Jinja2 templates over the
parameters, with the filters of judge/templates.py (`{{ a | tex }}`). A slip is what to tell whoever
picked that option: the mistake that leads there.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import templates

KINDS = ("choice", "multi", "number", "order", "line")
LANGS = ("en", "vi")
COUNT = 12
MAX_WORDS = {"ASK": 45, "WHY": 50, "option": 18, "slip": 35, "hint": 35}
SUMMARY = "_summary.py"
FIGURE = re.compile(r"!\[[^\]]*\]\(figure:([\w-]+)\)")


def mix(*terms) -> str:
    """A combination in LaTeX, for question files: mix((2, "a_1"), (-1, "a_2")) is `2\\,a_1 - a_2`."""
    out = ""
    for c, x in terms:
        size = "" if abs(c) == 1 else f"{templates.num(abs(c))}\\,"
        out += (f" {'-' if c < 0 else '+'} " if out else "-" if c < 0 else "") + size + x
    return out


def files(root: Path, only: list[str] = []) -> list[Path]:
    """Every question, or those of the skills (`dot-product`) and questions (`dot-product/sign`) named."""
    found = sorted(f for f in root.glob("*/*.py") if not f.name.startswith("_"))
    return [f for f in found if not only or f.parent.name in only or name(f) in only]


def name(path: Path) -> str:
    return f"{path.parent.name}/{path.stem}"


def _module(path: Path):
    spec = importlib.util.spec_from_file_location("short_" + re.sub(r"\W", "_", name(path)), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _seed(path: Path, mod) -> str:
    """The name a question draws its numbers from: its own, or the one it had before it was moved."""
    return getattr(mod, "SEED", name(path))


def _rng(name: str, index: int, salt: int = 0):
    import numpy as np

    seed = int.from_bytes(hashlib.sha256(name.encode()).digest()[:4], "big")
    return np.random.default_rng([seed, index, salt])


def _in(text, lang: str, p: dict) -> str:
    """A text in one language, filled in."""
    if isinstance(text, dict):
        text = text[lang]
    return templates.render(text, p).strip()


def _pair(entry):
    """(text, slip) of a wrong option, the slip None when it has none."""
    return entry if isinstance(entry, tuple) else (entry, None)


def _draw(path: Path, mod) -> list[dict]:
    """The parameters of each version: COUNT different ones, or as many as twenty times the tries give."""
    if not hasattr(mod, "make"):
        return [{}]
    n, found = int(getattr(mod, "COUNT", COUNT)), {}
    for index in range(20 * n):
        p = templates.plain(mod.make(_rng(_seed(path, mod), index)))
        found.setdefault(json.dumps(p, sort_keys=True), p)
        if len(found) == n:
            break
    for p in found.values():
        if hasattr(mod, "check"):
            mod.check(p)
    return list(found.values())


def _version(path: Path, mod, index: int, p: dict) -> dict:
    kind = mod.KIND
    texts, slips, key = [], [], None
    if kind in ("choice", "multi"):
        right = [mod.RIGHT] if kind == "choice" else list(mod.RIGHT)
        wrong = [_pair(w) for w in mod.WRONG]
        entries = [(t, None) for t in right] + wrong
        order = [int(i) for i in _rng(_seed(path, mod), index, 1).permutation(len(entries))]
        texts = [entries[i][0] for i in order]
        slips = [entries[i][1] for i in order]
        key = sorted(k for k, i in enumerate(order) if i < len(right))
    elif kind == "order":
        n = len(mod.STEPS)
        salt, order = 1, list(range(n))
        while order == list(range(n)):
            order = [int(i) for i in _rng(_seed(path, mod), index, salt).permutation(n)]
            salt += 1
        texts = [mod.STEPS[i] for i in order]
        key = [order.index(i) for i in range(n)]  # the shown steps, in the order to tap them
    elif kind == "line":
        texts = list(mod.LINES)
        key = [int(p[mod.BAD] if isinstance(mod.BAD, str) else mod.BAD)]
    elif kind == "number":
        key = float(p[mod.ANSWER])
    out = {"key": key}
    for lang in LANGS:
        page = {"ask": _in(mod.ASK, lang, p), "why": _in(mod.WHY, lang, p), "hints": [_in(h, lang, p) for h in getattr(mod, "HINTS", [])]}
        if kind == "number":
            page["slips"] = [[float(p[n]), _in(t, lang, p)] for n, t in getattr(mod, "SLIPS", [])]
        else:
            page["options"] = [_in(t, lang, p) for t in texts]
            if any(slips):
                page["slips"] = [None if s is None else _in(s, lang, p) for s in slips]
        if hasattr(mod, "figures"):
            from draw import to_html

            page["figures"] = {k: to_html(d) for k, d in mod.figures(p, lang).items()}
        out[lang] = page
    return out


def load(path: Path) -> dict:
    mod = _module(path)
    return {
        "id": name(path),
        "rev": hashlib.sha256(path.read_bytes()).hexdigest()[:12],  # a reported question returns once it changed
        "skill": path.parent.name,
        "also": list(getattr(mod, "ALSO", [])),
        "kind": mod.KIND,
        "seconds": mod.SECONDS,
        "gist": (mod.__doc__ or "").strip(),
        "composer": getattr(mod, "COMPOSER", None),
        "reviewer": getattr(mod, "REVIEWER", None),
        "versions": [_version(path, mod, i, p) for i, p in enumerate(_draw(path, mod))],
    }


def bank(root: Path, only: list[str] = []) -> dict:
    """Every question as the web asks it. One that fails to load is left out, so it cannot take the
    page down; verify reports it."""
    import sys

    questions = []
    for f in files(root, only):
        try:
            questions.append(load(f))
        except Exception as e:  # noqa: BLE001
            print(f"shorts: {name(f)}: {type(e).__name__}: {e}", file=sys.stderr)
    return {"questions": questions}


def words(text: str) -> int:
    """How long a text reads: words, with a formula as one and a figure as none."""
    text = FIGURE.sub(" ", text)
    text = re.sub(r"\$\$.+?\$\$|\$.+?\$", " formula ", text, flags=re.S)
    return len(text.split())


def errors(path: Path, skills: set[str]) -> list[str]:
    """What keeps one question from being asked."""
    out: list[str] = []
    say = lambda text: out.append(f"{name(path)}: {text}")  # noqa: E731
    try:
        mod = _module(path)
        q = load(path)
    except Exception as e:  # noqa: BLE001
        return [f"{name(path)}: {type(e).__name__}: {e}"]
    if q["kind"] not in KINDS:
        return [f"{name(path)}: KIND is one of {', '.join(KINDS)}, not {q['kind']}"]
    for s in [q["skill"], *q["also"]]:
        if s not in skills:
            say(f"{s} is not a skill of the syllabus")
    if hasattr(mod, "SEED") and (mod.SEED == name(path) or not re.fullmatch(r"[a-z0-9-]+/[a-z0-9-]+", str(mod.SEED))):
        say("SEED is the name it had before it was moved, `<skill>/<name>`; without one it draws from its own")
    if not q["gist"]:
        say("no docstring: one line on what it asks")
    if not q["composer"]:
        say("no COMPOSER (the model that wrote it)")
    if not 5 <= q["seconds"] <= 45:
        say(f"SECONDS is {q['seconds']}: these take 10 to 30")
    if not 1 <= len(getattr(mod, "HINTS", [])) <= 3:
        say("HINTS holds one to three hints")
    if hasattr(mod, "make") and not hasattr(mod, "check"):
        say("has make but no check(p), the second way to the answer")
    if len(q["versions"]) < (6 if hasattr(mod, "make") else 1):
        say(f"make draws only {len(q['versions'])} different versions")
    seen: dict[str, int] = {}
    for i, v in enumerate(q["versions"]):
        at = f"version {i}"
        for lang in LANGS:
            page = v[lang]
            shown = [page["ask"], page["why"], *page["hints"], *page.get("options", []), *(s for s in page.get("slips", []) if isinstance(s, str))]
            for text, limit in [(page["ask"], "ASK"), (page["why"], "WHY"), *((h, "hint") for h in page["hints"]), *((o, "option") for o in page.get("options", [])),
                                *((s if isinstance(s, str) else s[1], "slip") for s in page.get("slips", []) if s)]:
                if not text:
                    say(f"{at} ({lang}): an empty {limit}")
                # Vietnamese writes a word per syllable: more words for the same length
                if words(text) > MAX_WORDS[limit] * (1.4 if lang == "vi" else 1):
                    say(f"{at} ({lang}): {limit} has {words(text)} words, more than {MAX_WORDS[limit]}: {text[:50]}…")
            for wanted in FIGURE.findall(" ".join(shown)):
                svg = page.get("figures", {}).get(wanted)
                if svg is None:
                    say(f"{at} ({lang}): no figure {wanted}")
                    continue
                try:
                    ET.fromstring(svg)
                except ET.ParseError as e:
                    say(f"{at} ({lang}): figure {wanted} is not well-formed: {e}")
            opts = page.get("options")
            if opts is not None:
                drawn = [FIGURE.sub(lambda m: page.get("figures", {}).get(m[1], m[1]), o) for o in opts]
                if len(set(drawn)) != len(opts):
                    say(f"{at} ({lang}): two options are the same")
                if not (4 if q["kind"] == "multi" else 3) <= len(opts) <= 6:
                    say(f"{at}: {len(opts)} options")
        if q["kind"] == "number":
            told = re.compile(r"(?<![\d._])" + re.escape(templates.num(v["key"])) + r"(?![\d.]*\d)")
            for lang in LANGS:
                if any(told.search(h) for h in v[lang]["hints"]) and not told.search(v[lang]["ask"]):
                    say(f"{at} ({lang}): a hint gives the answer, {templates.num(v['key'])}")
            if not math.isfinite(v["key"]):
                say(f"{at}: the answer is {v['key']}")
            if len(templates.num(v["key"])) > 6 or abs(float(templates.num(v["key"])) - v["key"]) > 1e-9:
                say(f"{at}: {v['key']} is long to type")
            if any(abs(s[0] - v["key"]) < 1e-9 for s in v["en"]["slips"]):
                say(f"{at}: a slip gives the right answer")
            if len({round(s[0], 9) for s in v["en"]["slips"]}) < len(v["en"]["slips"]):
                say(f"{at}: two slips are the same number, so one is never shown")
        elif q["kind"] == "line" and not 0 <= v["key"][0] < len(v["en"]["options"]):
            say(f"{at}: BAD is not a line")
        look = json.dumps([v["en"]["ask"], sorted(v["en"].get("options", [])), v["en"].get("figures")], sort_keys=True)
        if look in seen:
            say(f"versions {seen[look]} and {i} are the same question")
        seen[look] = i
        if len(out) > 8:
            return [*out[:8], f"{name(path)}: …"]
    return out


def shared_seeds(root: Path, chosen: list[Path]) -> list[str]:
    """Questions that draw from one seed: a SEED copied into a new file, or a new file under the old name of a moved one."""
    by: dict[str, list[Path]] = {}
    for f in files(root):
        try:
            by.setdefault(str(_seed(f, _module(f))), []).append(f)
        except Exception:  # noqa: BLE001, S112 -- errors() reports a file that does not load
            continue
    return [f"{' and '.join(name(f) for f in fs)} draw from one seed, {seed}: a new question has no SEED and no name that another has as its SEED"
            for seed, fs in by.items() if len(fs) > 1 and set(fs) & set(chosen)]


def verify(root: Path, skills: set[str], concepts: Path, only: list[str] = []) -> bool:
    found = files(root, only)
    folders = sorted({f.parent for f in found})
    bad = [e for f in found for e in errors(f, skills)] + shared_seeds(root, found) + [
        f"{d.name}: no {SUMMARY}, which See why opens" for d in folders if not (d / SUMMARY).is_file() and not (concepts / f"{d.name}.py").is_file()]
    for e in bad:
        print(f"shorts: {e}")
    print(f"shorts: {len(found)} questions, {len(bad)} errors")
    return not bad

"""Lunabitat judge.

    python3 judge/judge.py list                       every problem as JSON (frontmatter + statement)
    python3 judge/judge.py run <slug> <solution.py|predictions.npy|answer.md|answer.json> [--checkpoint N]
                         [--variant V] [--artifacts DIR]
                                                      judge a solution, print the result as JSON;
                                                      with DIR, draw the sample tests there (F-008)
    python3 judge/judge.py page <slug> [--variant V] [--lang vi]   the pages of one variant filled in, and
                                                      the fields of its answer checkpoints (F-011, D-018), in a
                                                      content language (D-021; English where no translation exists)
    python3 judge/judge.py answer-ref <slug> [--checkpoint N] [--variant V]   ref.py's values as the
                                                      answer form sends them (end-to-end tests)
    python3 judge/judge.py lock <slug> ...            write variants.lock: the variants as released, which verify
                                                      then keeps from changing under attempts (F-011)
    python3 judge/judge.py samples <slug> [--checkpoint N]   draw the sample tests, print their manifest (F-007)
    python3 judge/judge.py verify [slug ...]          reference solutions must AC, wrong/ ones must not;
                                                      problems needing what LUNABITAT_WORKER_CAPS lacks are skipped
    python3 judge/judge.py shorts [skill…]            the short questions (F-012) as the web asks them, as JSON
    python3 judge/judge.py verify-shorts [skill…]     only their checks (verify without slugs runs them too)
    python3 judge/judge.py concepts                   the concepts (D-022) as the web shows them, as JSON
    python3 judge/judge.py verify-concepts [id…]      only their checks (verify without slugs runs them too)
    python3 judge/judge.py concept-catalog            every concept on one line: id, title, other names, first sentence, what links it
    python3 judge/judge.py concept-catalog kernel "standard deviation" …    those that fit each query, best first; the others by id
    python3 judge/judge.py concept-catalog --page <slug>    the concepts a problem links, and those it names without a link
    python3 judge/judge.py concept <id>…              a concept in full, in English
    python3 judge/judge.py envs [--prune]             build every problem's environment; --prune drops unused ones
    python3 judge/judge.py catalog                    every problem on one line: slug, subject, rating, skills, gist
    python3 judge/judge.py coverage [subject…]        problems per skill of the syllabus (problems/syllabus/); gaps (D-013)
    python3 judge/judge.py syllabus                   the learning maps as JSON (D-027): subjects, stages, blocks with their gate
                                                      and skills, and the way through the core stages (judge/catalog.py)

A problem lives in problems/<slug>/:
    problem.md   frontmatter + statement (markdown); the frontmatter holds title, `subject:` (a file
                 of problems/syllabus/, required), rating, tags,
                 similar, `skills: [id, ...]` (ids from problems/syllabus/) and `gist:` (one line:
                 what the problem computes), which verify requires (judge/catalog.py, D-013), plus
                 `composer:` (the model that wrote it, required) and `reviewer:` (the one that
                 reviewed it, once a review was applied), shown on the problem page. What the page
                 assumes is linked, `[words](concept:id)`, to a text of concepts/ (judge/concepts.py,
                 D-022); `after_ac: [id, ...]` lists the linked ones that would give the solution
                 away, which open once the problem is accepted; `assumes: [id, ...]` lists the linked ones
                 that are in its `skills` but that another problem teaches: it only uses them, they are open
    gen.py       tests() -> list of dicts of keyword arguments (numpy arrays or scalars), seeded;
                 keys starting with "_" are hidden ground truth: passed to check.py, never to the solution
    ref.py       the reference solution
    check.py     optional: check(expected, got, args) -> (ok, message) or (ok, message, score);
                 default compares arrays. A score {"correct": k, "total": n, "need": fraction}
                 makes the problem scored (F-009): every test is run and the result reports
                 correct / total over all tests; AC still means every test reached `need`.
                 A score in a unit of its own (D-031): {"value": 14, "unit": "sweeps", "better":
                 "higher" or "lower", "pass": 13}; the result reports the mean over the tests
                 beside the verdict, and check() says itself, with ok, whether the mark was reached.
                 Where every test must reach the mark, "over": "worst" reports the worst test; "and":
                 "damage at most 4" says beside the pass mark what else must hold
    base.py      optional (D-031): the program the learner is given and may change in a few places;
                 the frontmatter says in how many lines, `max_changed_lines: 2` (judge/edits.py). The
                 editor starts from it, it stands word for word on the page, and verify makes sure
                 that it fails as it is
    program.py   optional (D-031): the program a problem asks to break. It stands word for word on the
                 page, and check.py imports it, so that what is judged is what the page shows
    selfcheck.py optional: errors() -> list of what is wrong, run by verify: whatever else the page
                 claims and no test sees, such as "it was right on 10,000 random inputs"
    system.py    optional (D-031): the solution plays turn by turn against what this file defines, in
                 the judge's process, out of the solution's reach. A test is then a number of games:

                     class System:
                         def __init__(self, args): ...     # the test's arguments, the hidden ones too
                         games = 400                       # calls of solve() in this test
                         def start(self, g): return {}     # optional: arguments of game g alone
                         def act(self, g, action): ...     # the reply: a number or a list; raise
                                                           # ValueError("...") to refuse the action
                         def end(self, g, result): ...     # optional: a dict, what the game was worth

                 solve(**args, act=act) is called once per game; check() gets the results stacked and
                 the dicts of end() as args["_games"]. Only the solution's own time counts
    try.py       optional, beside system.py: what the learner downloads to run a solution at home, so that nobody
                 has to write an `act` first. A short program that says `from solution import solve`, plays a
                 few games of its own (never one of the judge's) and prints what came out. It shows the rules
                 of the page, not the trick; verify runs it with the reference
    visual.py    optional: render(args, expected, got, v) -> rows, how to draw a test (judge/visual.py)
    figures.py   optional: one function per figure of the pages, f(p) -> a drawing (judge/draw.py, D-020);
                 p is the variant's parameters, None on the overview or without variants. A page
                 shows a figure with a line of its own, `![caption](figure:name)`; `page` and `list`
                 hand the drawings to the web, and verify draws every figure on every variant.
                 `show(p) -> dict` adds numbers the text needs (a test, a reduced vector) to what
                 the templates see, without touching the variant or its lock. Both may take a second
                 argument, `lang` ("en", "vi"), to write their words in the page's language
    *.vi.md      optional: the Vietnamese translation of a page file beside it (problem.vi.md,
                 checkpoint.vi.md, after.vi.md; D-021). Its body replaces the English body; its
                 frontmatter may only override `title` and `label_<field>`. It keeps the English
                 file's `<!-- page -->` breaks, so the pages of an attempt line up; verify checks
                 problem.md frontmatter `samples: N` (default 2) or `samples: [0, 3]` picks the
                 visible sample tests: shown on the statement, drawn after a submission;
                 `tables: [name]` and `label_maps: [name]` tell the default drawing which arrays
                 are rows of numbers and which are label maps ("expected" names the output);
                 `sample_expected: false` leaves the reference's output out of the sample's .npz,
                 for a problem whose output is itself a solution (trained weights)
                 problem.md frontmatter `libraries: [opencv]` lists the extra libraries allowed
                 (dependency groups in pyproject.toml); solutions run in an environment with
                 exactly numpy plus those (judge/envs.py, D-006)
                 problem.md frontmatter `needs: [gpu]` lists what the judging machine must offer
                 (D-010); a submission waits until a machine with it is on
    wrong/       optional: solutions that must fail; the filename starts with the verdict they
                 must get, e.g. tle_naive.py, wa_off_by_one.py, rte_shape.py

A multi-step problem (D-011) keeps only its opening in problem.md (context, goal, conventions;
never a list of its checkpoints, which the learner finds in the attempt) and has one folder per checkpoint,
problems/<slug>/checkpoints/NN-name/, holding checkpoint.md (frontmatter that overrides the
problem's, e.g. `title`, `kind`, `needs`, `time_budget`, plus that step's brief) and the files
above (gen.py, ref.py, check.py, visual.py, wrong/), and optionally after.md: pages shown once the
checkpoint is AC (what the result means, a lead-in to the next one). The web walks an attempt
through these pages (D-014): the brief, a submit page, the result, the after pages; a line
`<!-- page -->` in checkpoint.md or after.md starts a new page, and the samples show on the first
brief page. Where the question of a brief (or of a one-step problem) ends, hints may follow, opened
one by one (F-015): the first between `<!-- hints -->` and `<!-- /hints -->`, each further one after
a `<!-- hint -->`, every mark on a line of its own. `--checkpoint N` (from 0) picks one; a one-step problem is checkpoint 0.
    kind: code          the default: a solve() function, judged as above
    kind: predictions   gen.py makes one test (the test set); the statement offers its inputs as
                        inputs.npz and the submission is an .npy of outputs, checked by check.py;
                        ref.py and wrong/*.py are code whose output is graded the same way
    kind: text          a written answer, graded by an AI model against the public rubric.md of
                        the folder (D-012, judge/grader.py); no code runs, so the checkpoint needs
                        `ai` (a machine with the API keys). ref.md must AC and wrong/wa_*.md must WA,
                        every time over VERIFY_TEXT_RUNS gradings, with a small spread of points
    kind: answer        the learner types numbers, vectors and matrices into a form (D-018,
                        judge/answers.py); ref.py and wrong/wa_*.py define answer(p) -> dict of
                        values, compared within `tolerance` (default 1e-4), optionally up to sign,
                        scale, order or span. A field may also be answered on a figure (things to
                        place) or on a listing (lines to mark), D-031. No code runs, so it has no
                        samples and no environment
    time_budget: S      a fixed time limit of S seconds per test instead of the reference factor
                        (training within a compute budget)

Variants (F-011, judge/templates.py): problems/<slug>/variants.py with make(rng) -> dict gives each
attempt one of COUNT versions (default 30). The briefs, after pages and field labels of answer
checkpoints are Jinja2 templates over those parameters, and ref.py's answer(p) receives them.
Verify checks every variant: ref.py must AC on each, every wrong answer must WA on each; and once
`judge.py lock` has written variants.lock, that no variant has changed since.

The time limit of each test is max(tl_min, tl_factor * reference time on the same machine),
the reference time being the fastest of REF_TIMING_RUNS runs, so limits stay fair on a slow machine (Raspberry Pi) without calibration.
"""

from __future__ import annotations

import hashlib
import importlib.util
import inspect
import json
import os
import re
import selectors
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import answers
import catalog
import concepts
import draw
import edits
import envs
import grader
import shorts
import templates
import visual

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS = Path(os.environ.get("LUNABITAT_PROBLEMS", ROOT / "problems"))
CACHE = Path(os.environ.get("LUNABITAT_CACHE", ROOT / ".cache" / "judge"))
RUNNER = Path(__file__).resolve().parent / "runner.py"
SYLLABUS = PROBLEMS / "syllabus"
SHORTS = Path(os.environ.get("LUNABITAT_SHORTS", ROOT / "shorts"))  # short questions (F-012)
CONCEPTS = Path(os.environ.get("LUNABITAT_CONCEPTS", ROOT / "concepts"))  # what pages assume (D-022)

KINDS = ("code", "predictions", "text", "answer")  # how a checkpoint is submitted (D-011); more come with problems that need them
VERIFY_TEXT_RUNS = 3  # gradings of each sample answer in verify (D-012)
TEXT_SPREAD = 0.2  # largest spread of points between gradings of one answer, as a fraction of the total
DEFAULTS = {"tl_factor": 5.0, "tl_min": 0.5, "mem_mb": 1024, "tolerance": 1e-6, "entry": "solve", "samples": 2, "needs": []}
STARTUP_GRACE = 10.0  # seconds allowed for interpreter + numpy import + loading the solution
GPU_STARTUP_GRACE = 30.0  # the same with torch and its CUDA libraries, read from a cold disk after a boot
REF_TIMING_RUNS = 3  # the reference runs this many times; each test keeps its fastest time


# ---------------------------------------------------------------- problem files

def parse_frontmatter(text: str) -> tuple[dict, str]:
    if not text.startswith("---\n"):
        return {}, text
    head, _, body = text[4:].partition("\n---\n")
    meta: dict = {}
    for line in head.splitlines():
        line = line.split(" #", 1)[0].rstrip()
        if not line or ":" not in line:
            continue
        key, _, value = line.partition(":")
        meta[key.strip()] = _value(value.strip())
    return meta, body.lstrip("\n")


def _value(v: str):
    if v.startswith("[") and v.endswith("]"):
        # a comma inside quotes belongs to its entry
        return [_value(x.strip()) for x in re.findall(r"""\s*("[^"]*"|'[^']*'|[^,]+)""", v[1:-1]) if x.strip()]
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    for cast in (int, float):
        try:
            return cast(v)
        except ValueError:
            pass
    return v


def checkpoint_dirs(slug: str) -> list[Path]:
    """The checkpoint folders of a multi-step problem (D-011), in order; [] for a one-step problem."""
    base = PROBLEMS / slug / "checkpoints"
    return sorted(d for d in base.iterdir() if (d / "checkpoint.md").is_file()) if base.is_dir() else []


LANGS = ("en", "vi")  # content languages (D-021): English is the source, the others translations beside it
PAGE_BREAK = re.compile(r"^\s*<!--\s*page\s*-->\s*$", re.M)
HINTS = re.compile(r"^<!-- hints -->[ \t]*\n(.*?)^<!-- /hints -->[ \t]*$", re.M | re.S)  # F-015
HINT = re.compile(r"^<!-- hint -->[ \t]*$", re.M)
HINT_MARK = re.compile(r"<!--\s*/?\s*hints?\s*-->")
HINT_WORDS = 35  # as for Shorts: only to catch an explanation; good ones are much shorter


def translated(path: Path, lang: str) -> Path:
    """The translation of a page file beside it (checkpoint.vi.md for checkpoint.md), else the file."""
    if lang == "en":
        return path
    t = path.with_name(f"{path.stem}.{lang}{path.suffix}")
    return t if t.is_file() else path


def _read_page(path: Path, lang: str = "en") -> tuple[dict, str]:
    """A page file's frontmatter and body in `lang`: the translation's body where there is one, and the
    English frontmatter with the translation's `title` and `label_<field>` laid over it."""
    meta, body = parse_frontmatter(path.read_text(encoding="utf8"))
    t = translated(path, lang)
    if t != path:
        tmeta, body = parse_frontmatter(t.read_text(encoding="utf8"))
        meta = {**meta, **{k: v for k, v in tmeta.items() if k == "title" or k.startswith("label_")}}
    return meta, body


def translations(slug: str) -> list[str]:
    """The content languages a problem has a translation in, besides English."""
    folder = PROBLEMS / slug
    files = [*folder.glob("*.md"), *(f for d in checkpoint_dirs(slug) for f in d.glob("*.md"))]
    return [lang for lang in LANGS[1:] if any(f.name.endswith(f".{lang}.md") for f in files)]


def load_problem(slug: str, with_env: bool = False, checkpoint: int = 0, lang: str = "en") -> dict:
    """A problem, or one checkpoint of a multi-step problem: the checkpoint's frontmatter overrides
    the problem's, and its folder holds gen.py, ref.py, check.py, visual.py and wrong/. `lang` picks
    the translation of the texts (D-021); everything else is the English files'."""
    folder = PROBLEMS / slug
    meta, statement = _read_page(folder / "problem.md", lang)
    explicit = set(meta)
    meta = {**DEFAULTS, **meta, "slug": slug, "key": slug, "checkpoint": checkpoint, "kind": meta.get("kind", "code")}
    meta["statement"] = statement
    meta["dir"] = folder
    dirs = checkpoint_dirs(slug)
    if dirs:
        if not 0 <= checkpoint < len(dirs):
            raise ValueError(f"{slug} has checkpoints 0..{len(dirs) - 1}, not {checkpoint}")
        cmeta, cstatement = _read_page(dirs[checkpoint] / "checkpoint.md", lang)
        meta.update(cmeta)
        explicit |= set(cmeta)
        meta.update(dir=dirs[checkpoint], key=f"{slug}@{checkpoint}", checkpoint_statement=cstatement)
        meta.setdefault("kind", "code")
    elif checkpoint != 0:
        raise ValueError(f"{slug} has no checkpoints")
    if meta["kind"] not in KINDS:
        raise ValueError(f"{slug}: unknown kind {meta['kind']!r} (known: {', '.join(KINDS)})")
    meta["libraries"] = envs.libraries(meta)
    meta["needs"] = sorted(set([meta["needs"]] if isinstance(meta["needs"], str) else meta["needs"] or []))
    if meta["kind"] == "text":  # graded by an AI model: only a machine with the keys (D-012)
        meta["needs"] = sorted({*meta["needs"], "ai"})
    elif "ai" in meta["needs"]:  # the worker hands the AI keys to `ai` jobs: no submitted code may run in one
        raise ValueError(f"{meta['key']}: only a text checkpoint may need `ai`")
    if meta["kind"] == "answer" and "tolerance" not in explicit:
        meta["tolerance"] = answers.DEFAULT_TOLERANCE
    meta["variants"] = templates.count(folder)
    if with_env and meta["kind"] not in ("text", "answer"):
        meta["python"] = envs.python_for(meta)
    return meta


def _edit(problem: dict) -> dict | None:
    """The program a step hands out, and how many of its lines may change (judge/edits.py)."""
    base = _read_if(problem["dir"] / "base.py")
    return None if base is None else {"base": base, "max": int(problem["max_changed_lines"])}


def list_problems() -> list[dict]:
    """Every problem for the web app; a multi-step one lists its checkpoints (their statements,
    kinds and needs), and its own `needs` is everything any checkpoint needs."""
    out = []
    for folder in sorted(PROBLEMS.iterdir()):
        if (folder / "problem.md").is_file():
            p = load_problem(folder.name)
            dirs = checkpoint_dirs(folder.name)
            if dirs:
                steps = [load_problem(folder.name, checkpoint=i) for i in range(len(dirs))]
                p["checkpoints"] = [
                    {"index": i, "title": c.get("title", f"Checkpoint {i + 1}"), "kind": c["kind"], "needs": c["needs"],
                     "statement": c["checkpoint_statement"], "time_budget": c.get("time_budget"), "entry": c["entry"],
                     "libraries": c["libraries"], "after": _read_if(dirs[i] / "after.md"),
                     "skills": catalog.skills_of(parse_frontmatter((dirs[i] / "checkpoint.md").read_text(encoding="utf8"))[0]),
                     "rubric": _read_if(dirs[i] / "rubric.md") if c["kind"] == "text" else None,
                     "edit": _edit(c)}
                    for i, c in enumerate(steps)
                ]
                p["needs"] = sorted({n for c in steps for n in c["needs"]})
                # load_problem merged checkpoint 0 into p: the problem's own title and gist win,
                # and its skills are its own plus every checkpoint's
                own, _ = parse_frontmatter((folder / "problem.md").read_text(encoding="utf8"))
                p.update({k: own[k] for k in ("title", "gist", "after_ac", "assumes") if k in own})
                p["skills"] = sorted({*catalog.skills_of(own), *(s for c in steps for s in catalog.skills_of(c))})
                p["libraries"] = sorted({g for c in steps for g in c["libraries"]})
            else:
                p["edit"] = _edit(p)
            texts = [p["statement"]]
            if not p["variants"]:  # these pages reach the web as they are; with variants, `page` draws them
                texts += [t for c in p.get("checkpoints") or [] for t in (c["statement"], c["after"])]
            try:
                p["figures"] = figures(folder.name, figure_names(*texts), None)
            except Exception as e:  # verify reports it; the web shows the figure as missing
                p["figures"] = {}
                print(f"figures of {folder.name}: {e}", file=sys.stderr)
            p["translations"] = {lang: _translation(folder.name, lang, p) for lang in translations(folder.name)}
            for k in ("dir", "key", "checkpoint", "checkpoint_statement"):
                p.pop(k, None)
            out.append(p)
    return out


def _translation(slug: str, lang: str, p: dict) -> dict:
    """What the web needs of a problem in another language: its title, overview, the texts of its
    checkpoints (English where a page has no translation) and the figures of those that reach the web
    as they are (the overview; every page of a problem without variants)."""
    folder = PROBLEMS / slug
    meta, statement = _read_page(folder / "problem.md", lang)
    steps = []
    for i, d in enumerate(checkpoint_dirs(slug)):
        cmeta, cstatement = _read_page(d / "checkpoint.md", lang)
        steps.append({"title": cmeta.get("title", f"Checkpoint {i + 1}"), "statement": cstatement,
                      "after": _read_if(translated(d / "after.md", lang))})
    texts = [statement] + ([] if p["variants"] else [t for c in steps for t in (c["statement"], c["after"])])
    try:
        drawn = figures(slug, figure_names(*texts), None, lang)
    except Exception as e:  # verify reports it
        drawn = {}
        print(f"figures of {slug} ({lang}): {e}", file=sys.stderr)
    pages = [folder / "problem.md", *(f for d in checkpoint_dirs(slug) for f in (d / "checkpoint.md", d / "after.md") if f.is_file())]
    complete = all(translated(f, lang) != f for f in pages)  # else some pages show in English
    return {"title": meta.get("title", p["title"]), "statement": statement, "checkpoints": steps, "figures": drawn,
            "complete": complete}


FIGURE = re.compile(r"^!\[[^\]\n]*\]\(figure:([\w-]+)\)[ \t]*$", re.M)
FIGURE_MAX_KB = 160
_FIGURE_MODULES: dict = {}


def figure_names(*texts: str | None) -> list[str]:
    """The figures that pages name, `![caption](figure:name)` on a line of its own (D-020)."""
    return sorted({n for t in texts if t for n in FIGURE.findall(t)})


def _figures_module(slug: str):
    """A problem's figures.py, loaded once per version of the file; None when it has none."""
    path = PROBLEMS / slug / "figures.py"
    if not path.is_file():
        return None
    key = (str(path), path.stat().st_mtime_ns)
    if key not in _FIGURE_MODULES:
        _FIGURE_MODULES[key] = _import(path, f"figures_{slug.replace('-', '_')}")
    return _FIGURE_MODULES[key]


def _with_lang(fn, p, lang: str):
    """Call a figure function or `show` with the page's language when it takes one."""
    return fn(p, lang) if len(inspect.signature(fn).parameters) >= 2 else fn(p)


def page_values(slug: str, p: dict, lang: str = "en") -> dict:
    """What a page is filled with: the variant's parameters, plus the numbers figures.py's `show(p)`
    works out for the text (D-020). Those are not part of the variant, so they never move variants.lock."""
    module = _figures_module(slug)
    show = getattr(module, "show", None) if module else None
    return {**p, **_with_lang(show, p, lang)} if p and callable(show) else p


def figures(slug: str, names: list[str], p: dict | None, lang: str = "en") -> dict[str, str]:
    """Each named figure of a problem drawn for the parameters p (None: no variant), as HTML, with its
    words in `lang` when the function takes it."""
    if not names:
        return {}
    module = _figures_module(slug)
    if module is None:
        raise ValueError(f"{slug}: its pages name figures ({', '.join(names)}) but it has no figures.py")
    out = {}
    for name in names:
        fn = getattr(module, name.replace("-", "_"), None)
        if not callable(fn):
            raise ValueError(f"{slug}: figures.py has no function {name.replace('-', '_')}()")
        out[name] = draw.to_html(_with_lang(fn, p, lang))
    return out


def _read_if(path: Path) -> str | None:
    return path.read_text(encoding="utf8") if path.is_file() else None


def machine_caps() -> set[str]:
    """What this machine offers (LUNABITAT_WORKER_CAPS, e.g. "gpu"), as for the worker (D-010)."""
    return {c.strip() for c in os.environ.get("LUNABITAT_WORKER_CAPS", "").split(",") if c.strip()}


def runnable_here(problem: dict) -> bool:
    return set(problem["needs"]) <= machine_caps()


def _import(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# ---------------------------------------------------------------- tests and expected outputs

def _fingerprint(problem: dict) -> str:
    h = hashlib.sha256(envs.key_of(problem["python"]).encode())
    h.update(f"timing runs {REF_TIMING_RUNS}".encode())  # how reference times are measured
    for name in ("gen.py", "ref.py", "problem.md", "checkpoint.md", "check.py", "system.py", "program.py"):
        if (problem["dir"] / name).is_file():
            h.update((problem["dir"] / name).read_bytes())
    if problem["dir"] != PROBLEMS / problem["slug"]:  # a checkpoint: the problem's own frontmatter counts too
        h.update((PROBLEMS / problem["slug"] / "problem.md").read_bytes())
    return h.hexdigest()[:16]


class _locked:
    """An exclusive lock on a problem's cache: the web app may draw samples while a submission
    of the same problem is being judged."""

    def __init__(self, slug: str):
        CACHE.mkdir(parents=True, exist_ok=True)
        self.path = CACHE / f"{slug}.lock"

    def __enter__(self):
        import fcntl

        self.file = open(self.path, "w")
        fcntl.flock(self.file, fcntl.LOCK_EX)

    def __exit__(self, *exc):
        self.file.close()  # releases the lock


def prepare(problem: dict) -> tuple[Path, int, list[float]]:
    """Write the tests and the reference outputs and times, once per version of the problem."""
    with _locked(problem["key"]):
        return _prepare(problem)


def _prepare(problem: dict) -> tuple[Path, int, list[float]]:
    import numpy as np

    folder = CACHE / problem["key"] / _fingerprint(problem)
    meta_file = folder / "ref.json"
    if meta_file.is_file():
        meta = json.loads(meta_file.read_text())
        return folder, meta["n"], meta["times"]

    _clear_versions(problem["key"], folder.name, inputs=False)
    # A prepare killed halfway (a restart, a power cut) leaves this folder without ref.json: start over.
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    tests = _write_tests(problem, folder)

    system = _system(problem, folder)
    res = _run(problem["dir"] / "ref.py", problem, folder, len(tests), "expected", limits=None, system=system)
    if res["verdict"] != "AC":
        shutil.rmtree(folder)
        raise RuntimeError(f"reference solution of {problem['slug']} failed: {res}")
    times = [t["time"] for t in res["tests"]]
    # The time limits scale with these, so a slow outlier would let a too-slow solution pass:
    # keep each test's fastest of a few runs.
    for _ in range(0 if problem.get("time_budget") else REF_TIMING_RUNS - 1):  # a fixed budget needs no timing
        again = _run(problem["dir"] / "ref.py", problem, folder, len(tests), "timing", limits=None, system=system)
        if again["verdict"] == "AC":
            times = [min(a, t["time"]) for a, t in zip(times, again["tests"])]
    for f in [*folder.glob("*.timing.npy"), *folder.glob("*.timing.games.json")]:
        f.unlink()
    meta = {"n": len(tests), "times": times}
    check = _checker(problem, folder, folder, got_suffix="expected")
    scores = [check(i)[1] for i in range(len(tests))]
    if any(scores):
        meta["reference"] = _total_score(scores)
        if not _reached(meta["reference"]):
            shutil.rmtree(folder)
            raise RuntimeError(f"reference solution of {problem['slug']} scores{_score_text({'score': meta['reference']})}, short of the pass mark")
    meta_file.write_text(json.dumps(meta))
    return folder, len(tests), times


def _clear_versions(key: str, keep: str, inputs: bool) -> None:
    """Drop older versions of a checkpoint's cache, of one kind only: a process that cannot run the
    checkpoint (inputs-*) and one that can (with the reference's outputs) may share the cache on a
    dev machine, and must not delete each other's folder while it is being read."""
    base = CACHE / key
    for d in base.iterdir() if base.is_dir() else []:
        if d.is_dir() and d.name != keep and d.name.startswith("inputs-") == inputs:
            shutil.rmtree(d, ignore_errors=True)


def _write_tests(problem: dict, folder: Path) -> list[dict]:
    import numpy as np

    tests = _import(problem["dir"] / "gen.py", f"gen_{problem['key']}").tests()
    if problem["kind"] == "predictions" and len(tests) != 1:
        raise RuntimeError(f"{problem['key']}: a predictions checkpoint has exactly one test (the test set), not {len(tests)}")
    for i, args in enumerate(tests):
        np.savez(folder / f"{i}.npz", **{k: np.asarray(v) for k, v in args.items() if not k.startswith("_")})
        hidden = {k: np.asarray(v) for k, v in args.items() if k.startswith("_")}
        if hidden:
            np.savez(folder / f"{i}.hidden.npz", **hidden)
    return tests


def prepare_inputs(problem: dict) -> tuple[Path, int]:
    """Only the tests, without the reference's outputs: what a machine that cannot run a checkpoint
    (a GPU one on the Pi) still needs to show and offer its samples. gen.py runs in the judge's
    own Python, so it never needs the checkpoint's libraries."""
    h = hashlib.sha256(b"inputs only")
    for f in (problem["dir"] / "gen.py", problem["dir"] / "checkpoint.md", PROBLEMS / problem["slug"] / "problem.md"):
        if f.is_file():
            h.update(f.read_bytes())
    folder = CACHE / problem["key"] / f"inputs-{h.hexdigest()[:16]}"
    with _locked(problem["key"]):
        if not (folder / "inputs.json").is_file():
            _clear_versions(problem["key"], folder.name, inputs=True)
            shutil.rmtree(folder, ignore_errors=True)  # left half-written by an interrupted run
            folder.mkdir(parents=True)
            (folder / "inputs.json").write_text(json.dumps({"n": len(_write_tests(problem, folder))}))
    return folder, json.loads((folder / "inputs.json").read_text())["n"]


def sample_indices(problem: dict, n: int) -> list[int]:
    if problem["kind"] == "predictions":
        return []  # its one test is the hidden test set
    value = problem.get("samples", 2)
    picked = list(range(int(value))) if isinstance(value, (int, float)) else [int(i) for i in value]
    return [i for i in picked if 0 <= i < n]


BETTER = ("higher", "lower")


def _total_score(scores: list[dict | None]) -> dict:
    """One score for all tests: items right out of all (F-009), or a measured value (D-031), the mean or the worst."""
    scored = [s for s in scores if s]
    if any("value" in s for s in scored):
        first = scored[0]
        same = ("unit", "better", "pass", "over", "and")
        if any({k: s.get(k) for k in same} != {k: first.get(k) for k in same} for s in scored):
            raise ValueError("every test of a problem scores in the same unit, direction and pass mark")
        if first.get("over", "mean") not in ("mean", "worst"):
            raise ValueError("a score in a unit is taken `over` the tests as their mean or their worst")
        if first["better"] not in BETTER or not str(first["unit"]).strip():
            raise ValueError(f"a score in a unit needs `unit` and `better`: {' or '.join(BETTER)}")
        values = [float(s["value"]) for s in scored]
        worst = min(values) if first["better"] == "higher" else max(values)
        out = {"value": worst if first.get("over") == "worst" else sum(values) / len(values),
               "unit": str(first["unit"]), "better": first["better"], "pass": float(first["pass"])}
        return out | ({"and": str(first["and"])} if first.get("and") else {})
    correct = sum(int(s["correct"]) for s in scored)
    total = sum(int(s["total"]) for s in scored)
    return {"score": correct / total if total else 0.0, "correct": correct, "total": total, "need": max(float(s["need"]) for s in scored)}


def _reached(score: dict) -> bool:
    """Whether a total score reaches its pass mark."""
    if "value" in score:
        return score["value"] >= score["pass"] if score["better"] == "higher" else score["value"] <= score["pass"]
    return score["score"] >= score["need"]


# ---------------------------------------------------------------- running

def _system(problem: dict, hidden: Path):
    """Makes the system of test i for a problem that is played (system.py), from the test's arguments
    in the cache; None for any other problem."""
    file = problem["dir"] / "system.py"
    if not file.is_file():
        return None
    return lambda i: _import(file, f"system_{problem['key']}").System(_load_args(hidden, i))


def _played(system, i: int, msg: dict, state: dict) -> dict:
    """The system's answer to one message of the runner; `state` holds the games of the test so far."""
    def plain(x):
        import numpy as np

        return x.tolist() if isinstance(x, (np.ndarray, np.generic)) else x

    if state.get("test") != i:
        state.clear()
        state.update(test=i, system=system(i), game=-1, records=[])
    s = state["system"]
    if msg["status"] == "game":
        if msg["game"] >= int(s.games):
            return {"over": True}
        state["game"] = msg["game"]
        extra = s.start(msg["game"]) if hasattr(s, "start") else None
        return {"args": {k: plain(v) for k, v in (extra or {}).items()}}
    if msg["status"] == "act":
        try:
            return {"reply": plain(s.act(state["game"], msg["action"]))}
        except (ValueError, TypeError, KeyError, IndexError) as e:
            return {"refused": str(e)}
    record = s.end(state["game"], msg["result"]) if hasattr(s, "end") else None
    state["records"].append({k: plain(v) for k, v in (record or {}).items()})
    return {}


def _run(solution: Path, problem: dict, folder: Path, n: int, suffix: str, limits: list[float] | None, check=None, system=None) -> dict:
    """Run a solution over all tests, stopping at the first failure (a scored wrong answer does
    not stop it: scored problems report the score over every test). Without limits, never TLE.

    `check(i)` is called as soon as test i finishes and returns an error message for a wrong
    answer, so a wrong answer on test 2 is reported without running the remaining tests.
    `system(i)` makes what test i is played against (system.py); its games are kept beside the outputs.
    """
    # The runner's address-space cap is a safety net only; CUDA reserves far more virtual memory
    # than it uses, so a GPU checkpoint runs without it (peak resident memory is still judged)
    as_cap = 0 if "gpu" in problem["needs"] else int(problem["mem_mb"])
    grace = GPU_STARTUP_GRACE if "gpu" in problem["needs"] else STARTUP_GRACE
    cmd = [problem["python"], "-I", str(RUNNER), str(solution), str(problem["entry"]), str(folder), str(n), suffix, str(as_cap)] + (["play"] if system else [])
    # One thread for BLAS/OpenMP: fair timing on any machine, and no per-thread memory overhead.
    env = {**os.environ, **{k: "1" for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")}}
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE if system else subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=tempfile.gettempdir(), env=env)
    playing: dict = {}
    sel = selectors.DefaultSelector()
    sel.register(proc.stdout, selectors.EVENT_READ)

    results: list[dict] = []
    first_wa: tuple[int, str] | None = None
    current = None  # (test index, wall clock deadline)
    deadline = time.monotonic() + grace
    # Several messages can arrive while a test is being checked. All of them are taken off the pipe at
    # once and handled in turn before the next wait: a message left in a buffer would not wake
    # select, and a slow test would run against the deadline of the test before it.
    waiting: list[bytes] = []
    partial = b""

    def finish(verdict: str, **extra) -> dict:
        if proc.poll() is None:
            proc.kill()
        proc.wait()
        return {"verdict": verdict, "tests": results, **extra}

    while True:
        timeout = deadline - time.monotonic() if deadline else None
        if not waiting and timeout is not None and timeout <= 0:
            if current is not None:
                peak = _peak_mb(proc.pid)
                if peak > float(problem["mem_mb"]):
                    results.append({"test": current, "verdict": "MLE", "time": None, "mem": peak})
                    return finish("MLE", failed_test=current, detail=f"peak memory {peak:.0f} MB, limit {problem['mem_mb']} MB")
                results.append({"test": current, "verdict": "TLE", "time": limits[current] if limits else None})
                return finish("TLE", failed_test=current)
            return finish("RTE", failed_test=0, detail="the solution took too long to load")
        if not waiting:
            if not sel.select(timeout):
                continue
            chunk = os.read(proc.stdout.fileno(), 65536)
            if not chunk:
                break
            *waiting, partial = (partial + chunk).split(b"\n")
            continue
        line = waiting.pop(0).strip()
        if not line:
            continue
        msg = json.loads(line)
        i = msg["test"]
        if msg["status"] in ("game", "act", "ended"):
            t0 = time.monotonic()
            reply = _played(system, i, msg, playing)
            try:
                proc.stdin.write(json.dumps(reply) + "\n")
                proc.stdin.flush()
            except BrokenPipeError:
                continue  # the runner is gone: what it left on the pipe says why
            deadline += time.monotonic() - t0  # the system's time is not the solution's
        elif msg["status"] == "start":
            current = i
            deadline = time.monotonic() + (limits[i] * 1.5 + 1.0 if limits else 3600)
        elif msg["status"] == "done":
            current = None
            deadline = time.monotonic() + grace
            if limits and msg.get("mem", 0) > float(problem["mem_mb"]):
                results.append({"test": i, "verdict": "MLE", "time": msg["time"], "mem": msg["mem"]})
                return finish("MLE", failed_test=i, detail=f"peak memory {msg['mem']:.0f} MB, limit {problem['mem_mb']} MB")
            if limits and msg["time"] > limits[i]:
                results.append({"test": i, "verdict": "TLE", "time": msg["time"]})
                return finish("TLE", failed_test=i)
            if system:
                (folder / f"{i}.{suffix}.games.json").write_text(json.dumps(playing["records"]))
            message, score = check(i) if check else (None, None)
            entry = {"test": i, "verdict": "OK" if message is None else "WA", "time": msg["time"], "mem": msg.get("mem")}
            if score:
                entry["score"] = score
            results.append(entry)
            if message is not None:
                if not score:
                    return finish("WA", failed_test=i, detail=message)
                first_wa = first_wa or (i, message)  # scored problems run every test (F-009)
        elif msg["status"] == "error":
            detail = msg.get("detail", "")
            if i < 0:
                return finish("RTE", failed_test=0, detail="could not load the solution:\n" + envs.explain_import_error(detail, problem))
            verdict = "MLE" if "MemoryError" in detail else "RTE"
            detail = envs.explain_import_error(detail, problem)
            results.append({"test": i, "verdict": verdict})
            return finish(verdict, failed_test=i, detail=detail)

    proc.wait()
    if len(results) < n:
        stderr = proc.stderr.read()[-2000:]
        failed = current if current is not None else len(results)
        results.append({"test": failed, "verdict": "RTE"})
        return {"verdict": "RTE", "tests": results, "failed_test": failed, "detail": f"process exited with code {proc.returncode}\n{stderr}".strip()}
    if first_wa:
        return {"verdict": "WA", "tests": results, "failed_test": first_wa[0], "detail": first_wa[1]}
    return {"verdict": "AC", "tests": results}


def _peak_mb(pid: int) -> float:
    """Peak resident memory of a live process (Linux), 0 if unknown."""
    try:
        for line in Path(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith("VmHWM:"):
                return int(line.split()[1]) / 1024
    except OSError:
        pass
    return 0.0


def _load_args(folder: Path, i: int) -> dict:
    import numpy as np

    args = {}
    for name in (f"{i}.npz", f"{i}.hidden.npz"):
        if (folder / name).is_file():
            with np.load(folder / name, allow_pickle=False) as data:
                args.update({k: (v.item() if v.ndim == 0 else v) for k, v in data.items()})
    return args


def _checker(problem: dict, expected_dir: Path, out_dir: Path, got_suffix: str = "out"):
    """A per-test checker returning (message or None, score or None). Expected outputs stay in
    the cache, out of the solution's reach."""
    import numpy as np

    check_file = problem["dir"] / "check.py"
    custom = _import(check_file, f"check_{problem['slug']}").check if check_file.is_file() else None
    tol = float(problem["tolerance"])

    def check(i: int) -> tuple[str | None, dict | None]:
        expected = np.load(expected_dir / f"{i}.expected.npy", allow_pickle=False)
        got = np.load(out_dir / f"{i}.{got_suffix}.npy", allow_pickle=False)
        score = None
        if custom:
            args = _load_args(expected_dir, i)
            games = out_dir / f"{i}.{got_suffix}.games.json"
            if games.is_file():
                args["_games"] = json.loads(games.read_text())
            ok, message, *rest = custom(expected, got, args)
            score = rest[0] if rest else None
        else:
            ok, message = default_check(expected, got, tol)
        return (None if ok else (message or "wrong answer")), score

    return check


def default_check(expected, got, tol: float) -> tuple[bool, str]:
    import numpy as np

    if expected.shape != got.shape:
        return False, f"wrong shape: expected {expected.shape}, got {got.shape}"
    if expected.size == 0:
        return True, ""
    try:
        diff = np.abs(expected.astype(np.float64) - got.astype(np.float64))
    except (TypeError, ValueError):
        return False, f"wrong type: expected {expected.dtype}, got {got.dtype}"
    if not np.all(np.isfinite(got.astype(np.float64))):
        return False, "output contains NaN or infinity"
    bad = diff > tol * np.maximum(1.0, np.abs(expected.astype(np.float64)))
    if bad.any():
        idx = tuple(int(x) for x in np.argwhere(bad)[0])
        return False, f"at index {idx}: expected {expected[idx].item()!r}, got {got[idx].item()!r} (max abs error {diff.max():.3g})"
    return True, ""


def time_limits(problem: dict, ref_times: list[float]) -> list[float]:
    """Relative to the reference on this machine, or a fixed budget (`time_budget:` seconds per test,
    for training within a compute budget, D-011)."""
    if problem.get("time_budget"):
        return [float(problem["time_budget"])] * len(ref_times)
    return [max(float(problem["tl_min"]), float(problem["tl_factor"]) * t) for t in ref_times]


MAX_PREDICTIONS_MB = 64


def judge(slug: str, solution: Path, artifacts: Path | None = None, checkpoint: int = 0, variant: int | None = None) -> dict:
    problem = load_problem(slug, with_env=True, checkpoint=checkpoint)
    if problem["kind"] == "text":
        return _judge_text(problem, solution)
    if problem["kind"] == "answer":
        return _judge_answer(problem, solution, variant)
    base = _read_if(problem["dir"] / "base.py")
    if base is not None:
        why = edits.refusal(base, solution.read_text(encoding="utf8", errors="replace"), int(problem["max_changed_lines"]))
        if why:
            return {"verdict": "WA", "detail": why, "tests": []}
    folder, n, ref_times = prepare(problem)
    if problem["kind"] == "predictions" and solution.suffix != ".py":
        return _judge_predictions(problem, folder, solution)
    limits = time_limits(problem, ref_times)

    with tempfile.TemporaryDirectory(prefix="luna-") as work:
        work = Path(work)
        for i in range(n):
            _link_or_copy(folder / f"{i}.npz", work / f"{i}.npz")
        sol = work / "solution.py"
        shutil.copy(solution, sol)
        res = _run(sol, problem, work, n, "out", limits, check=_checker(problem, folder, work), system=_system(problem, folder))
        if artifacts is not None:
            res["visuals"] = _draw_samples(problem, folder, n, artifacts, prefix="t", out_dir=work)
    res["n_tests"] = n
    scores = [t["score"] for t in res["tests"] if t.get("score")]
    if scores:
        res["score"] = _total_score(scores)  # {score, correct, total, need}
    if res["verdict"] == "AC":
        res["max_time"] = max((t["time"] for t in res["tests"]), default=0.0)
    return res


def _judge_predictions(problem: dict, folder: Path, file: Path) -> dict:
    """A predictions checkpoint: the submission is an .npy of outputs for the one (hidden) test."""
    import numpy as np

    if file.stat().st_size > MAX_PREDICTIONS_MB * 1024 * 1024:
        return {"verdict": "WA", "detail": f"the file is larger than {MAX_PREDICTIONS_MB} MB", "tests": [], "n_tests": 1}
    with tempfile.TemporaryDirectory(prefix="luna-") as work:
        work = Path(work)
        try:
            got = np.load(file, allow_pickle=False)
            if not isinstance(got, np.ndarray):
                raise ValueError("expected one array saved with np.save, not an .npz archive")
            np.save(work / "0.out.npy", got)
        except Exception as e:  # noqa: BLE001
            return {"verdict": "WA", "detail": f"could not read the predictions: {e}", "tests": [], "n_tests": 1}
        message, score = _checker(problem, folder, work)(0)
    test = {"test": 0, "verdict": "OK" if message is None else "WA", "time": None}
    res = {"verdict": "AC" if message is None else "WA", "tests": [test], "n_tests": 1}
    if message is not None:
        res.update(failed_test=0, detail=message)
    if score:
        test["score"] = score
        res["score"] = _total_score([score])
    return res


def _judge_text(problem: dict, file: Path) -> dict:
    """A text checkpoint: the AI grader scores the answer against the rubric (D-012). Nothing is
    run. A grader that cannot grade gives JUDGE_ERROR, never a verdict on the answer."""
    rubric = grader.load_rubric(problem["dir"])
    try:
        answer = file.read_text(encoding="utf8")
    except UnicodeDecodeError:
        return {"verdict": "WA", "detail": "the answer is not UTF-8 text", "tests": [], "n_tests": 1}
    if not answer.strip():
        return {"verdict": "WA", "detail": "the answer is empty", "tests": [], "n_tests": 1}
    if len(answer) > grader.MAX_ANSWER_CHARS:
        return {"verdict": "WA", "detail": f"the answer is longer than {grader.MAX_ANSWER_CHARS} characters", "tests": [], "n_tests": 1}
    question = problem.get("checkpoint_statement") or problem["statement"]
    try:
        g = grader.grade(question, rubric, answer)
    except grader.GraderError as e:
        return {"verdict": "JUDGE_ERROR", "detail": f"the AI grader could not grade this answer: {e}",
                "ai": {"provider": None, "model": None, "usage": None, "cost_usd": e.cost_usd}}
    need = float(rubric["need"])
    ok = g["correct"] >= need * g["total"] - 1e-9
    score = {"correct": g["correct"], "total": g["total"], "need": need}
    res = {"verdict": "AC" if ok else "WA", "n_tests": 1,
           "tests": [{"test": 0, "verdict": "OK" if ok else "WA", "time": None, "score": score}],
           "score": _total_score([score]), "feedback": {"criteria": g["criteria"], "model": g["model"]},
           "ai": {k: g[k] for k in ("provider", "model", "usage", "cost_usd")}}
    if not ok:
        res.update(failed_test=0, detail=f"{g['correct']} of {g['total']} points; {need:.0%} of the points are needed")
    return res


def variant_params(problem: dict, variant: int | None) -> dict:
    """The parameters of the variant a submission answers; {} for a problem without variants."""
    if not problem["variants"]:
        return {}
    if variant is None:
        raise ValueError(f"{problem['slug']} has variants: say which one with --variant")
    return templates.params(PROBLEMS / problem["slug"], variant)


def answer_page(problem: dict, p: dict, lang: str = "en") -> tuple[dict, list[dict]]:
    """ref.py's values for the variant and the fields the form shows for them (labels in `lang` when the
    problem was loaded in it)."""
    ref = _import(problem["dir"] / "ref.py", f"ref_{problem['key']}").answer(p)
    return ref, answers.field_specs(problem, ref, render=_filler(problem, p, lang), handles=_handles(problem, p, lang), listing=_listing(problem, p, lang),
                                     figure=lambda name: draw.to_html(_made_by(problem, name, p, lang)))


def _from_theirs(problem: dict, p: dict, got: dict, expected: dict) -> dict:
    """What is right given what the learner sent, when ref.py's answer takes it as a second argument,
    `answer(p, got=None)`: a walk judged step by step from where the learner's own last step ended."""
    answer = _import(problem["dir"] / "ref.py", f"ref_{problem['key']}").answer
    if len(inspect.signature(answer).parameters) < 2:
        return expected
    theirs = answer(p, {k: v.tolist() for k, v in got.items()})
    if {k: answers.as_array(v).shape for k, v in theirs.items()} != {k: answers.as_array(v).shape for k, v in expected.items()}:
        raise ValueError(f"{problem['key']}: answer(p, got) has other fields or shapes than answer(p)")
    return theirs


def _made_by(problem: dict, name: str, p: dict, lang: str):
    """What the function `name` of the problem's figures.py returns for the variant."""
    module = _figures_module(problem["slug"])
    fn = getattr(module, name.replace("-", "_"), None) if module else None
    if not callable(fn):
        raise ValueError(f"{problem['slug']}: figures.py has no function {name.replace('-', '_')}()")
    return _with_lang(fn, p if problem["variants"] else None, lang)


def _listing(problem: dict, p: dict, lang: str = "en"):
    """Writes the text whose lines a field marks (D-031), by the name `marks_<field>` gives it."""
    def write_it(name: str) -> str | tuple[str, str]:
        made = _made_by(problem, name, p, lang)
        parts = made if isinstance(made, tuple) and len(made) == 2 else (made,)
        if not all(isinstance(t, str) and t.strip() for t in parts):
            raise TypeError(f"{problem['slug']}: lines of {name} are marked, so it returns their text, or (heading, text)")
        return made

    return write_it


def _handles(problem: dict, p: dict, lang: str = "en"):
    """Draws the figure a field is answered on (D-031), by the name `on_<field>` gives it."""
    def draw_it(name: str) -> draw.Handles:
        figure = _made_by(problem, name, p, lang)
        if not isinstance(figure, draw.Handles):
            raise TypeError(f"{problem['slug']}: {name} is answered on, so it returns draw.Handles, not {type(figure).__name__}")
        return figure

    return draw_it


def _filler(problem: dict, p: dict, lang: str = "en"):
    """Pages and labels go through Jinja only in a problem with variants; elsewhere `{{` is LaTeX."""
    if not problem["variants"]:
        return lambda s: s
    values = page_values(problem["slug"], p, lang)
    return lambda s: templates.render(s, values)


def _judge_answer(problem: dict, file: Path, variant: int | None) -> dict:
    """An answer checkpoint (D-018): each typed field against ref.py's value for the variant.
    Nothing the learner sent is run; entries are read by answers.evaluate."""
    p = variant_params(problem, variant)
    expected, specs = answer_page(problem, p)
    if file.stat().st_size > 256 * 1024:
        return {"verdict": "WA", "detail": "the answer is too large", "tests": [], "n_tests": 1}
    try:
        got = answers.read_submission(file.read_text(encoding="utf8", errors="replace"), specs)
    except answers.AnswerError as e:
        return {"verdict": "WA", "detail": f"the answer cannot be read: {e}", "tests": [], "n_tests": 1}
    try:
        expected = _from_theirs(problem, p, got, expected)
    except answers.AnswerError as e:  # answers.Refused: it breaks a rule that the page states; Missed: it does not do what is asked
        return {"verdict": "WA", "detail": str(e) if isinstance(e, answers.Missed) else f"not a valid answer: {e}", "tests": [], "n_tests": 1}
    rows = []
    for f in specs:
        ok, hint = answers.compare(expected[f["name"]], got[f["name"]], f)
        rows.append({"name": f["name"], "ok": ok, "message": hint})
        if "handles" in f:  # placed on a figure (D-031): each thing is judged by itself
            rows[-1]["entries"] = answers.near_enough(expected[f["name"]], got[f["name"]], f)
        if "listing" in f:
            rows[-1]["marks"] = True  # the page shows them on the listing again
    marks = [m for r in rows for m in r.get("entries", [r["ok"]])]
    correct, total = sum(marks), len(marks)
    score = {"correct": correct, "total": total, "need": 1.0}
    ok = correct == total
    res = {"verdict": "AC" if ok else "WA", "n_tests": 1,
           "tests": [{"test": 0, "verdict": "OK" if ok else "WA", "time": None, "score": score}],
           "score": _total_score([score]), "feedback": {"fields": rows}}
    if not ok:  # no failed_test: a form is one answer, not a test of many
        res["detail"] = f"{correct} of {total} answers right"
    return res


def page(slug: str, variant: int | None = None, lang: str = "en") -> dict:
    """What the web shows of one variant: every checkpoint's brief and after pages filled in, and
    the fields of its answer checkpoints. Without variants, the problem as written. `lang` picks the
    translation (D-021); a page without one stays English."""
    if lang not in LANGS:
        raise ValueError(f"no content language {lang!r}; there are {', '.join(LANGS)}")
    base = load_problem(slug)
    p = variant_params(base, variant)
    fill = _filler(base, p, lang)
    out = []
    dirs = checkpoint_dirs(slug)
    for k in range(max(1, len(dirs))):
        c = load_problem(slug, checkpoint=k, lang=lang)
        entry = {"index": k, "title": c.get("title", f"Checkpoint {k + 1}"),
                 "statement": fill(c.get("checkpoint_statement", c["statement"])),
                 "after": fill(_read_if(translated(dirs[k] / "after.md", lang))) if dirs else None}
        if c["kind"] == "answer":
            entry["fields"] = answer_page(c, p, lang)[1]
        out.append(entry)
    names = figure_names(*(t for e in out for t in (e["statement"], e["after"])))
    drawn = figures(slug, names, p if base["variants"] else None, lang)
    return {"variant": variant if base["variants"] else None, "lang": lang, "checkpoints": out, "figures": drawn}


def _draw_samples(problem: dict, folder: Path, n: int, dest: Path, prefix: str, out_dir: Path | None) -> list[dict]:
    """Draw the sample tests (only those; F-008 B), with the solution's output when there is one."""
    import numpy as np

    drawn = []
    for i in sample_indices(problem, n):
        got = None
        if out_dir is not None:
            out = out_dir / f"{i}.out.npy"
            if not out.is_file():
                continue  # the run stopped before this test
            got = np.load(out, allow_pickle=False)
        exp_file = folder / f"{i}.expected.npy"  # absent where the reference cannot run (prepare_inputs)
        expected = np.load(exp_file, allow_pickle=False) if exp_file.is_file() else None
        rows = visual.render(problem, _load_args(folder, i), expected, got)
        drawn.append({"test": i, "rows": visual.write(rows, dest, f"{prefix}{i}")})
    return drawn


def samples(slug: str, checkpoint: int = 0) -> dict:
    """Draw the sample tests once per version of the problem; also save each as a .npz to download.
    A predictions checkpoint has no samples but `inputs.npz`: the test set without its answers.
    On a machine that lacks what the checkpoint needs, the samples come without the reference's output."""
    problem = load_problem(slug, checkpoint=checkpoint)
    if problem["kind"] in ("text", "answer"):  # nothing to draw: the brief (and rubric or form) is the whole checkpoint
        return {"dir": "", "samples": [], "reference": None}
    if runnable_here(problem):
        problem["python"] = envs.python_for(problem)
        folder, n, _ = prepare(problem)
    else:
        folder, n = prepare_inputs(problem)
    h = hashlib.sha256(Path(visual.__file__).read_bytes() + Path(__file__).read_bytes())
    for name in ("visual.py", "try.py"):
        if (problem["dir"] / name).is_file():
            h.update((problem["dir"] / name).read_bytes())
    dest = folder / f"samples-{h.hexdigest()[:12]}"
    manifest = dest / "manifest.json"
    with _locked(problem["key"]):
        if not manifest.is_file():
            _write_samples(problem, folder, n, dest)
    return {"dir": str(dest.resolve()), **json.loads(manifest.read_text())}


def _write_samples(problem: dict, folder: Path, n: int, dest: Path) -> None:
    import numpy as np

    for old in folder.glob("samples-*"):
        shutil.rmtree(old, ignore_errors=True)
    dest.mkdir(parents=True, exist_ok=True)
    drawn = _draw_samples(problem, folder, n, dest, prefix="s", out_dir=None)
    drawn = [e for e in drawn if _load_args(folder, e["test"])]  # a solve() that takes nothing has no input to show
    for entry in drawn:
        i = entry["test"]
        args = {k: np.asarray(v) for k, v in _load_args(folder, i).items()}  # a sample's ground truth ("_" keys) is visible too
        if (folder / f"{i}.expected.npy").is_file() and str(problem.get("sample_expected", True)).lower() != "false":
            args["expected"] = np.load(folder / f"{i}.expected.npy")
        np.savez(dest / f"sample{i}.npz", **args)
        entry["npz"] = f"sample{i}.npz"
    ref = folder / "ref.json"
    manifest = {"samples": drawn, "reference": json.loads(ref.read_text()).get("reference") if ref.is_file() else None}
    if problem["kind"] == "predictions":
        np.savez(dest / "inputs.npz", **{k: v for k, v in _load_args(folder, 0).items() if not k.startswith("_")})
        manifest["inputs"] = "inputs.npz"
    if (problem["dir"] / "try.py").is_file():
        shutil.copyfile(problem["dir"] / "try.py", dest / "try.py")
        manifest["try"] = "try.py"
    (dest / "manifest.json").write_text(json.dumps(manifest))


def _link_or_copy(src: Path, dst: Path) -> None:
    """A hard link when possible (cheap), else a copy. Comparing st_dev is not enough: two mounts
    of the same filesystem (a sandboxed service's private /tmp and bind mounts) share st_dev but
    refuse links between them (EXDEV)."""
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy(src, dst)


def verify(slugs: list[str]) -> bool:
    """Every checkpoint: the reference must AC, each wrong/ solution must get the verdict its name
    starts with. A checkpoint needing what this machine lacks (e.g. a GPU) is skipped, not failed.
    For a predictions checkpoint, ref.py and wrong/*.py are code whose output is graded as the file.
    Every problem must also have a gist and skills from the syllabus, frontmatter that stays
    valid YAML, as GitHub renders it, and a solve signature on one line (judge/catalog.py); a
    block's gate has one checkpoint per skill of the block, each naming it in `skills: [<id>]`."""
    problems = list_problems()
    slugs = slugs or [p["slug"] for p in problems]
    errors = catalog.check([p for p in problems if p["slug"] in slugs], SYLLABUS, {p["slug"] for p in problems})
    for slug in slugs:
        for f in [PROBLEMS / slug / "problem.md", *(d / "checkpoint.md" for d in checkpoint_dirs(slug))]:
            errors += catalog.unsafe_frontmatter(f, str(f.relative_to(PROBLEMS)))
            meta, statement = parse_frontmatter(f.read_text(encoding="utf8"))
            errors += catalog.wrapped_signature(statement, meta.get("entry", DEFAULTS["entry"]), str(f.relative_to(PROBLEMS)))
    for slug in slugs:
        errors += _template_errors(slug)
        errors += _figure_errors(slug)
        errors += _translation_errors(slug)
        errors += _concept_errors(slug)
        errors += _hint_errors(slug)
    for e in errors:
        print(f"catalog: {e}")
    ok = not errors
    for slug in slugs:
        for k in range(max(1, len(checkpoint_dirs(slug)))):
            ok &= _verify_one(slug, k)
    return ok


def _template_errors(slug: str) -> list[str]:
    """Variants (F-011) only in problems with checkpoints, which an attempt walks with one variant;
    template tags only where the variant's parameters reach: the pages and labels of answer checkpoints."""
    errors = []
    folder = PROBLEMS / slug
    dirs = checkpoint_dirs(slug)
    has = templates.count(folder) > 0
    if has and not dirs:
        errors.append(f"{slug}: variants.py needs the checkpoint layout (an attempt holds the variant); one checkpoint is enough")
    if not dirs and load_problem(slug)["kind"] == "answer":
        errors.append(f"{slug}: an answer problem uses the checkpoint layout (the web shows forms on attempt pages); one checkpoint is enough")
    if has:
        changed = templates.lock_errors(folder)
        if changed is None:
            print(f"note: {slug} has no {templates.LOCK} yet; run `judge.py lock {slug}` when it lands")
        errors += [f"{slug}: {e}" for e in changed or []]
    if not has:  # nothing is rendered, so `{{` is only LaTeX (`{{l'_1}^2`)
        return errors
    if templates.has_tags(parse_frontmatter((folder / "problem.md").read_text(encoding="utf8"))[1]):
        errors.append(f"{slug}: problem.md is the overview every variant shares, so it has no template tags")
    for k, d in enumerate(dirs):
        c = load_problem(slug, checkpoint=k)
        tagged = templates.has_tags(c.get("checkpoint_statement")) or templates.has_tags(_read_if(d / "after.md"))
        if tagged and c["kind"] != "answer":
            errors.append(f"{c['key']}: template tags in its pages, but a {c['kind']} checkpoint does not read the variant")
    return errors


def _translation_errors(slug: str) -> list[str]:
    """Each translation (`*.vi.md`, D-021) sits beside an English file, keeps its page breaks, overrides
    only `title` and the labels of fields that exist, and renders on every variant with its figures,
    widgets with their words in its language (the English ones are built into the web)."""
    import xml.etree.ElementTree as ET

    folder = PROBLEMS / slug
    files = [*folder.glob("*.md"), *(f for d in checkpoint_dirs(slug) for f in d.glob("*.md"))]
    errors = []
    for f in files:  # labels keep their backslashes as typed: `\\ln` would end the line in KaTeX and print "ln"
        for k, v in parse_frontmatter(f.read_text(encoding="utf8"))[0].items():
            if k.startswith("label_") and re.search(r"\\\\[A-Za-z,;!]", str(v)):
                errors.append(f"{f.relative_to(PROBLEMS)}: {k} has a doubled backslash; a label is written like the page, with one")
    for lang in LANGS[1:]:
        found = [f for f in files if f.name.endswith(f".{lang}.md")]
        for t in found:
            src = t.with_name(t.name.replace(f".{lang}.md", ".md"))
            where = t.relative_to(PROBLEMS)
            if not src.is_file():
                errors.append(f"{where}: no English {src.name} beside it")
                continue
            smeta, sbody = parse_frontmatter(src.read_text(encoding="utf8"))
            tmeta, tbody = parse_frontmatter(t.read_text(encoding="utf8"))
            if len(PAGE_BREAK.findall(sbody)) != len(PAGE_BREAK.findall(tbody)):
                errors.append(f"{where}: {len(PAGE_BREAK.findall(tbody))} page breaks, the English has {len(PAGE_BREAK.findall(sbody))}")
            bad = [k for k in tmeta if k != "title" and not (k.startswith("label_") and k in smeta)]
            if bad:
                errors.append(f"{where}: a translation's frontmatter overrides only `title` and existing `label_<field>`, not {', '.join(bad)}")
            if src.name == "problem.md" and templates.count(folder) and templates.has_tags(tbody):
                errors.append(f"{where}: the overview every variant shares has no template tags")
        if not found:
            continue
        try:
            n = templates.count(folder)
            drawn = [figures(slug, figure_names(_read_page(folder / "problem.md", lang)[1]), None, lang)]
            drawn += [page(slug, v, lang)["figures"] for v in (range(n) if n else [None])]
        except Exception as e:
            errors.append(f"{slug} ({lang}): {type(e).__name__}: {e}")
            continue
        english = set()
        for figs in drawn:
            for name, svg in figs.items():
                try:
                    root = ET.fromstring(svg)
                except ET.ParseError as e:
                    errors.append(f"{slug} ({lang}): figure {name} is not well-formed: {e}")
                    continue
                if root.get("data-widget") and not json.loads(root.get("data-config")).get("labels"):
                    english.add((name, root.get("data-widget")))
        errors += [f"{slug} ({lang}): the widget of figure {name} has English words: write `{name.replace('-', '_')}(p, lang=\"en\")` "
                   f"and pass `lang=lang` to `Widget({kind!r}, …)`; a kind without words in `Widget.VIETNAMESE` (judge/draw.py) "
                   "needs `labels` in its config, in that language" for name, kind in sorted(english)]
    return errors[:8]


def _taught_elsewhere(skill: str, slug: str) -> bool:
    """Whether another problem declares the skill, in its overview or in a checkpoint. A gate only checks it."""
    gates = catalog.gates_of(catalog.load_syllabus(SYLLABUS)[0])
    return any(skill in catalog.skills_of(parse_frontmatter(f.read_text(encoding="utf8"))[0])
               for d in PROBLEMS.iterdir() if d.name not in {slug, *gates} and (d / "problem.md").is_file()
               for f in _pages(d.name) if f.name != "after.md")


def _pages(slug: str) -> list[Path]:
    """The files a problem's pages come from, in English: the overview, then each checkpoint's brief and after."""
    folder = PROBLEMS / slug
    return [folder / "problem.md", *(f for d in checkpoint_dirs(slug) for f in (d / "checkpoint.md", d / "after.md") if f.is_file())]


def _concept_errors(slug: str) -> list[str]:
    """The concepts the pages link (D-022): each exists and is linked once per page, a translation links
    the same ones. One that is a skill of the problem is in `assumes` when another problem teaches it and
    this one only uses it, else in `after_ac`, like one that gives the solution away."""
    folder = PROBLEMS / slug
    known = {i for i, _ in concepts.files(CONCEPTS, SHORTS)}
    own, _ = parse_frontmatter((folder / "problem.md").read_text(encoding="utf8"))
    shut, used = own.get("after_ac") or [], own.get("assumes") or []
    errors, linked = [], set()
    skills = set(catalog.skills_of(own))
    for f in _pages(slug):
        meta, body = parse_frontmatter(f.read_text(encoding="utf8"))
        skills |= set(catalog.skills_of(meta))
        where = str(f.relative_to(PROBLEMS))
        found = concepts.links(body)
        linked |= set(found)
        errors += concepts.link_errors(where, [body], known)
        for lang in translations(slug):
            t = translated(f, lang)
            if t != f and sorted(concepts.links(parse_frontmatter(t.read_text(encoding="utf8"))[1])) != sorted(found):
                errors.append(f"{t.relative_to(PROBLEMS)}: links other concepts than {f.name}")
    errors += [f"{slug}: links {i}, one of its own skills: in `assumes` if another problem teaches it and this one only uses it; "
               "if this one teaches it, leave the link out, or name it in `after_ac`" for i in sorted((linked & skills) - {*shut, *used})]
    errors += [f"{slug}: assumes {i}, but {why}" for i in used for why in [
        "no page links it" if i not in linked else "it is not in its `skills`: a link is enough" if i not in skills
        else "it is in `after_ac` too" if i in shut else "no other problem teaches it" if not _taught_elsewhere(i, slug) else None] if why]
    errors += [f"{slug}: after_ac names {i}, which no page links" for i in sorted(set(shut) - linked)]
    return errors


def _hint_errors(slug: str) -> list[str]:
    """The hints of the briefs (F-015): marks that pair, one to three short hints, none on a page that is read
    after the checkpoint is passed, and as many in a translation."""
    errors = []
    for f in _pages(slug):
        counts = {}
        for path in (f, *(t for lang in translations(slug) if (t := translated(f, lang)) != f)):
            where, text = path.relative_to(PROBLEMS), path.read_text(encoding="utf8")
            blocks = [HINT.split(b) for b in HINTS.findall(text)]
            if len(blocks) != len(HINT_MARK.findall(text)) - sum(len(b) - 1 for b in blocks) - len(blocks):
                errors.append(f"{where}: a hint mark without its pair: `<!-- hints -->`, `<!-- hint -->` between two, `<!-- /hints -->`, each on a line of its own")
                continue
            if blocks and f.name == "after.md":
                errors.append(f"{where}: hints belong in the brief")
            for hints in blocks:
                if not 1 <= len(hints) <= 3:
                    errors.append(f"{where}: {len(hints)} hints in one place, more than 3")
                limit = HINT_WORDS * (1 if path == f else 1.4)  # Vietnamese writes a word per syllable
                errors += [f"{where}: hint {i} is empty" if not h.strip() else f"{where}: hint {i} has {shorts.words(h)} words, more than {limit:.0f}"
                           for i, h in enumerate(hints, 1) if not h.strip() or shorts.words(h) > limit]
            counts[path] = [len(b) for b in blocks]
        if len({str(c) for c in counts.values()}) > 1:
            errors.append(f"{f.relative_to(PROBLEMS)}: its translation has other hints than the English")
    return errors


def _figure_errors(slug: str) -> list[str]:
    """Every figure the pages name, drawn as the web gets it: the overview's without a variant, the
    checkpoints' on every variant (D-020). Each must be well-formed and not too large."""
    import xml.etree.ElementTree as ET

    folder = PROBLEMS / slug
    overview = parse_frontmatter((folder / "problem.md").read_text(encoding="utf8"))[1]
    raw = [overview, *((d / "checkpoint.md").read_text(encoding="utf8") for d in checkpoint_dirs(slug)),
           *(_read_if(d / "after.md") for d in checkpoint_dirs(slug))]
    errors, drawn = [], []
    for f in sorted(folder.rglob("*.md")):  # the web would show such a line as a broken picture
        text = re.sub(r"\{\{.*?\}\}", "x", f.read_text(encoding="utf8"))  # a template's index is no bracket of the caption
        if (n := text.count("](figure:")) != (ok := len(FIGURE.findall(text))):
            errors.append(f"{f.relative_to(PROBLEMS)}: {n - ok} of {n} figures do not read as one: `![caption](figure:name)` "
                          "on a line of its own, no `[` or `]` in the caption")
    if not figure_names(*raw):
        return errors
    try:
        drawn.append(("overview", figures(slug, figure_names(overview), None)))
        n = templates.count(folder)
        for v in (range(n) if n else [None]):
            drawn.append((f"variant {v}" if v is not None else "pages", page(slug, v)["figures"]))
    except Exception as e:
        return [f"{slug}: figures: {type(e).__name__}: {e}"]
    for where, figs in drawn:
        for name, svg in figs.items():
            if len(svg) > FIGURE_MAX_KB * 1024:
                errors.append(f"{slug}: figure {name} ({where}) is {len(svg) // 1024} KB, more than {FIGURE_MAX_KB}")
            try:
                ET.fromstring(svg)
            except ET.ParseError as e:
                errors.append(f"{slug}: figure {name} ({where}) is not well-formed: {e}")
    return errors[:5]


def _verify_one(slug: str, k: int) -> bool:
    problem = load_problem(slug, checkpoint=k)
    name = problem["key"]
    if not runnable_here(problem):
        print(f"{name}: skipped (needs {', '.join(problem['needs'])}; set LUNABITAT_WORKER_CAPS on a machine that has it)")
        return True
    if problem["kind"] == "text":
        return _verify_text(slug, k, problem)
    if problem["kind"] == "answer":
        return _verify_answer(slug, k, problem)
    ok = True
    try:
        unfit = _edit_errors(problem) + _shown_errors(problem) + _own_errors(problem)
        if unfit:
            print(f"{name}: ERROR " + "; ".join(unfit))
            return False
        res = judge(slug, problem["dir"] / "ref.py", checkpoint=k)
        line = f"{name}: ref {res['verdict']}{_score_text(res)}"
        ok &= res["verdict"] == "AC"
        samples(slug, k)  # a drawing or sample bug fails verification too
        if unfit := _try_errors(problem):
            print(f"{name}: ERROR " + "; ".join(unfit))
            return False
    except Exception as e:  # noqa: BLE001
        print(f"{name}: ERROR {type(e).__name__}: {e}")
        return False
    for wrong in sorted((problem["dir"] / "wrong").glob("*.py")) if (problem["dir"] / "wrong").is_dir() else []:
        want = wrong.name.split("_", 1)[0].upper()
        r = judge(slug, wrong, checkpoint=k)
        got = r["verdict"]
        line += f", {wrong.name} {got}{_score_text(r)}{'' if got == want else f' (expected {want})'}"
        ok &= got == want
    print(line)
    return ok


def _shown_errors(problem: dict, name: str = "program.py") -> list[str]:
    """The pages of the step, in every language, that do not show this program of its folder word for word."""
    program = _read_if(problem["dir"] / name)
    if program is None:
        return []
    page = "checkpoint.md" if (problem["dir"] / "checkpoint.md").is_file() else "problem.md"
    pages = dict.fromkeys(translated(problem["dir"] / page, lang) for lang in LANGS)
    return [f"{file.name} does not show {name} word for word" for file in pages if program.strip() not in file.read_text(encoding="utf8")]


def _own_errors(problem: dict) -> list[str]:
    """What the step's own selfcheck.py finds wrong."""
    file = problem["dir"] / "selfcheck.py"
    return [str(e) for e in _import(file, f"selfcheck_{problem['key']}").errors()] if file.is_file() else []


def _try_errors(problem: dict) -> list[str]:
    """Whether try.py, which the learner runs at home beside a solution.py, runs with the reference and says something."""
    file = problem["dir"] / "try.py"
    if not file.is_file():
        return []
    with tempfile.TemporaryDirectory(prefix="luna-") as work:
        shutil.copyfile(file, Path(work) / "try.py")
        shutil.copyfile(problem["dir"] / "ref.py", Path(work) / "solution.py")
        try:
            r = subprocess.run([str(problem.get("python") or envs.python_for(problem)), "try.py"], cwd=work, capture_output=True, text=True, timeout=30)
        except subprocess.TimeoutExpired:
            return ["try.py takes more than 30 s with the reference"]
    if r.returncode or not r.stdout.strip():
        return ["try.py does not run with the reference: " + (r.stderr.strip().splitlines() or ["it prints nothing"])[-1]]
    return []


def _edit_errors(problem: dict) -> list[str]:
    """What is wrong with a step that hands out a program (base.py): the page must show it word for word in
    every language, it must fail as it is, and the reference and every wrong solution must keep to the limit,
    or they would be refused for their lines and test nothing."""
    base = _read_if(problem["dir"] / "base.py")
    if base is None:
        return ["max_changed_lines without a base.py"] if "max_changed_lines" in problem else []
    if not str(problem.get("max_changed_lines", "")).isdigit() or int(problem["max_changed_lines"]) < 1:
        return ["base.py needs `max_changed_lines: N` in the frontmatter"]
    out, limit = [], int(problem["max_changed_lines"])
    out += _shown_errors(problem, "base.py")
    for file in [problem["dir"] / "ref.py", *sorted((problem["dir"] / "wrong").glob("*.py"))]:
        why = edits.refusal(base, file.read_text(encoding="utf8"), limit)
        if why:
            out.append(f"{file.name}: {why}")
    if not out and judge(problem["slug"], problem["dir"] / "base.py", checkpoint=problem.get("checkpoint", 0))["verdict"] == "AC":
        out.append("base.py passes as it is")
    return out


def _verify_text(slug: str, k: int, problem: dict) -> bool:
    """A text checkpoint (D-012): ref.md must AC and every wrong/wa_*.md must WA, on each of
    VERIFY_TEXT_RUNS gradings, and the points of one answer may not spread by more than
    TEXT_SPREAD of the total. It calls the AI provider (1 + wrong answers) x runs times."""
    name = problem["key"]
    try:
        grader.load_rubric(problem["dir"])
    except (OSError, ValueError) as e:
        print(f"{name}: ERROR rubric.md: {e}")
        return False
    answers = [(problem["dir"] / "ref.md", "AC")]
    wrong = problem["dir"] / "wrong"
    answers += [(f, f.name.split("_", 1)[0].upper()) for f in sorted(wrong.glob("*.md"))] if wrong.is_dir() else []
    if len(answers) < 2:
        print(f"{name}: ERROR a text checkpoint needs ref.md and at least one wrong/wa_*.md")
        return False
    ok, parts, cost = True, [], 0.0
    for path, want in answers:
        verdicts, points, total = [], [], 0
        for _ in range(VERIFY_TEXT_RUNS):
            r = judge(slug, path, checkpoint=k)
            cost += (r.get("ai") or {}).get("cost_usd") or 0.0
            verdicts.append(r["verdict"])
            if "score" in r:
                points.append(r["score"]["correct"])
                total = r["score"]["total"]
        spread = (max(points) - min(points)) if points else 0
        good = all(v == want for v in verdicts) and len(points) == VERIFY_TEXT_RUNS and spread <= TEXT_SPREAD * total
        label = "ref" if path.name == "ref.md" else path.name
        note = "" if good else f" (expected {want} every time, spread at most {TEXT_SPREAD * total:.1f})"
        parts.append(f"{label} {'/'.join(verdicts)} {points}/{total}{note}")
        ok &= good
    print(f"{name}: " + ", ".join(parts) + f" (AI cost {cost:.4f} USD)")
    return ok


def _verify_answer(slug: str, k: int, problem: dict) -> bool:
    """An answer checkpoint: on every variant, the pages render, ref.py's values AC when typed into
    the form, and every wrong/wa_*.py gets WA. A wrong answer that passes even one variant fails
    verification: the generator must leave out the variants where the mistake goes unseen."""
    name = problem["key"]
    indices = list(range(problem["variants"])) or [None]
    wrong_dir = problem["dir"] / "wrong"
    wrongs = sorted(wrong_dir.glob("*.py")) if wrong_dir.is_dir() else []
    if not wrongs:
        print(f"{name}: ERROR an answer checkpoint needs at least one wrong/wa_*.py")
        return False
    if unfit := _own_errors(problem):
        print(f"{name}: ERROR " + "; ".join(unfit))
        return False
    passed = {w.name: [] for w in wrongs}
    with tempfile.TemporaryDirectory(prefix="luna-") as work:
        sub = Path(work) / "answer.json"
        for v in indices:
            try:
                p = variant_params(problem, v)
                page(slug, v)  # every page and label renders
                expected, specs = answer_page(problem, p)
                unfit = answers.figure_errors(problem, expected, specs, _handles(problem, p))
                if unfit:
                    print(f"{name}: ERROR on variant {v}: " + "; ".join(unfit))
                    return False
                sub.write_text(json.dumps({"fields": answers.form_values(expected, specs)}))
                r = _judge_answer(problem, sub, v)
                if r["verdict"] != "AC":
                    print(f"{name}: ERROR ref.py gets {r['verdict']} on variant {v}: {r.get('detail')}")
                    return False
                for w in wrongs:
                    if not w.name.startswith("wa_"):
                        print(f"{name}: ERROR {w.name}: a wrong answer is named wa_*.py")
                        return False
                    got = _import(w, f"wrong_{problem['key']}_{w.stem}").answer(p)
                    try:
                        sub.write_text(json.dumps({"fields": answers.form_values(got, specs)}))
                        verdict = _judge_answer(problem, sub, v)["verdict"]
                    except (KeyError, ValueError, TypeError):
                        verdict = "WA"  # a value the form could not even hold
                    if verdict == "AC":
                        passed[w.name].append(v)
            except Exception as e:  # noqa: BLE001
                print(f"{name}: ERROR on variant {v}: {type(e).__name__}: {e}")
                return False
    n = len(indices)
    parts = [f"ref AC on {n} variant{'s' if n > 1 else ''}" if indices != [None] else "ref AC"]
    ok = True
    for w, vs in passed.items():
        parts.append(f"{w} WA" + (f" (expected WA; AC on variants {vs[:8]})" if vs else ""))
        ok &= not vs
    print(f"{name}: " + ", ".join(parts))
    return ok


def _score_text(res: dict) -> str:
    s = res.get("score")
    if not s:
        return ""
    if "value" in s:
        return f" {s['value']:.6g} {s['unit']} ({'at least' if s['better'] == 'higher' else 'at most'} {s['pass']:.6g})"
    return f" {s['score']:.0%}/{s['need']:.0%}"


def build_envs(prune: bool) -> int:
    """Build the environment of every checkpoint this machine can judge; the Pi never builds
    a GPU problem's environment (gigabytes of CUDA libraries on its SD card)."""
    keys = set()
    for slug in [p["slug"] for p in list_problems()]:
        for k in range(max(1, len(checkpoint_dirs(slug)))):
            p = load_problem(slug, checkpoint=k)
            if not runnable_here(p) or p["kind"] in ("text", "answer"):
                print(f"{p['key']}: skipped ({'no environment: ' + p['kind'] + ' checkpoints run no submitted code' if p['kind'] in ('text', 'answer') else 'needs ' + ', '.join(p['needs'])})")
                continue
            try:
                python = envs.python_for(p)
            except envs.EnvError as e:
                print(f"{p['key']}: {e}", file=sys.stderr)
                return 1
            keys.add(envs.key_of(python))
            print(f"{p['key']}: numpy{''.join(', ' + g for g in p['libraries'])}")
    if prune:
        for name in envs.prune(keys):
            print(f"removed {name}")
    return 0


def main(argv: list[str]) -> int:
    if argv and argv[0] in ("run", "verify", "envs", "samples"):
        try:
            import numpy  # noqa: F401
        except ImportError:
            print(f"numpy is not installed for {sys.executable}. Run `uv sync` at the repository root.", file=sys.stderr)
            return 3
    if not argv or argv[0] not in ("list", "run", "verify", "envs", "samples", "catalog", "coverage", "syllabus", "page", "answer-ref", "lock", "shorts", "verify-shorts", "concepts", "concept-catalog", "concept", "verify-concepts"):
        print(__doc__)
        return 2
    if argv[0] == "list":
        print(json.dumps(list_problems(), ensure_ascii=False))
        return 0
    if argv[0] == "catalog":
        print(catalog.catalog(list_problems()))
        return 0
    if argv[0] == "coverage":
        print(catalog.coverage(list_problems(), SYLLABUS, argv[1:]))
        return 0
    if argv[0] == "syllabus":  # what the roadmap draws
        print(json.dumps(catalog.load_syllabus(SYLLABUS)[0], ensure_ascii=False))
        return 0
    if argv[0] == "shorts":
        print(json.dumps(shorts.bank(SHORTS, argv[1:]), ensure_ascii=False))
        return 0
    if argv[0] == "verify-shorts":
        return 0 if verify_shorts(argv[1:]) else 1
    if argv[0] == "concepts":
        print(json.dumps(concepts.bank(CONCEPTS, SHORTS), ensure_ascii=False))
        return 0
    if argv[0] in ("concept-catalog", "concept"):
        return look_up_concepts(argv[0], argv[1:])
    if argv[0] == "verify-concepts":
        return 0 if concepts.verify(CONCEPTS, SHORTS, argv[1:]) else 1
    if argv[0] == "envs":
        return build_envs("--prune" in argv)
    if argv[0] == "lock":
        for slug in argv[1:]:
            print(f"{slug}: {templates.write_lock(PROBLEMS / slug)} variants locked")
        return 0
    checkpoint = int(argv[argv.index("--checkpoint") + 1]) if "--checkpoint" in argv else 0
    variant = int(argv[argv.index("--variant") + 1]) if "--variant" in argv else None
    if argv[0] == "page":
        lang = argv[argv.index("--lang") + 1] if "--lang" in argv else "en"
        print(json.dumps(page(argv[1], variant, lang), ensure_ascii=False))
        return 0
    if argv[0] == "answer-ref":  # for end-to-end tests: ref.py's values as the form would send them
        problem = load_problem(argv[1], checkpoint=checkpoint)
        expected, specs = answer_page(problem, variant_params(problem, variant))
        print(json.dumps({"fields": answers.form_values(expected, specs)}))
        return 0
    if argv[0] == "samples":
        print(json.dumps(samples(argv[1], checkpoint)))
        return 0
    if argv[0] == "run":
        artifacts = Path(argv[argv.index("--artifacts") + 1]).resolve() if "--artifacts" in argv else None
        try:
            print(json.dumps(judge(argv[1], Path(argv[2]).resolve(), artifacts, checkpoint, variant)))
        except (envs.EnvError, ValueError) as e:
            print(json.dumps({"verdict": "JUDGE_ERROR", "detail": str(e)}))
        return 0
    ok = verify(argv[1:])
    if not argv[1:]:
        ok &= verify_shorts([])
        ok &= concepts.verify(CONCEPTS, SHORTS)
    return 0 if ok else 1


def look_up_concepts(command: str, args: list[str]) -> int:
    """`concept-catalog [words…] [--page slug]` and `concept <id>…`: how those who write pages find a concept."""
    syllabus, _ = catalog.load_syllabus(SYLLABUS)
    texts = {p["slug"]: [f.read_text(encoding="utf8") for f in _pages(p["slug"])] for p in list_problems()}
    bank = concepts.Bank(CONCEPTS, SHORTS, {s: set(concepts.links(*ts)) for s, ts in texts.items()},
                         {s: i["text"] for s, i in catalog.all_skills(syllabus).items()})
    if command == "concept":
        if unknown := [a for a in args if a not in bank.all] or ([] if args else ["(no id)"]):
            print(f"no concept {', '.join(unknown)}; `concept-catalog <words>` finds one", file=sys.stderr)
            return 1
        print("\n\n---\n\n".join(bank.read(a) for a in args))
        return 0
    page, words = None, list(args)
    if "--page" in words:
        at = words.index("--page")
        page = words[at + 1] if at + 1 < len(words) else ""
        del words[at:at + 2]
        if page not in texts:
            print(f"no problem {page!r}", file=sys.stderr)
            return 1
        parsed = [parse_frontmatter(t) for t in texts[page]]
        own = {s for meta, _ in parsed for s in catalog.skills_of(meta)}
        rated = sorted((p.get("rating") or 0, p["slug"], p["skills"]) for p in list_problems()
                       if p["slug"] not in {page, *catalog.gates_of(syllabus)})
        print(bank.named(f"{page} ({parsed[0][0].get('rating')})", [body for _, body in parsed], own,
                         lambda s: next((f"{slug} {rating}" for rating, slug, skills in rated if s in skills), "")))
    if words or not page:
        print(bank.search(words) if words else bank.catalog())
    return 0


def verify_shorts(only: list[str]) -> bool:
    """The short questions: judge/shorts.py says what each must hold to."""
    syllabus, _ = catalog.load_syllabus(SYLLABUS)
    return shorts.verify(SHORTS, set(catalog.all_skills(syllabus)), CONCEPTS, only)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

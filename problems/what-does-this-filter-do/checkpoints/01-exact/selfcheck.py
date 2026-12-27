"""What the pages of this step state and no test sees: their numbers, the example, the program of the page after, the errors."""
import importlib.util
import re
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def _load(path):
    spec = importlib.util.spec_from_file_location(f"{path.parent.name}_{path.stem}".replace("-", "_"), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _program(page):
    """solve() as the page after prints it."""
    space = {"np": np}
    exec(re.search(r"```python\n(def solve.*?)```", page, re.S).group(1), space)
    return space["solve"]


def _refused(system, *pictures):
    """What the system says to the last of these pictures, or None when it takes them all."""
    try:
        for picture in pictures:
            system.act(0, picture)
    except ValueError as e:
        return str(e)
    return None


def errors():
    out = []
    say = lambda ok, what: ok or out.append(what)  # noqa: E731
    brief, after = ((HERE / f"{name}.md").read_text(encoding="utf8") for name in ("checkpoint", "after"))
    system, tests, figures = _load(HERE / "system.py"), _load(HERE / "gen.py").tests(), _load(HERE.parents[1] / "figures.py")

    say([len(t["_weights"]) for t in tests] == [50] * 4, "the page says 200 filters in four tests of 50")
    total = int(figures.filtered(figures.PICTURE, figures.WEIGHTS)[figures.AT])
    say(f"add up to {total}." in brief, f"the nine products of the figure add up to {total}")
    right = np.zeros((3, 3))
    right[1, 2] = 1
    reply = system.System({"_weights": right[None]}).act(0, [[10, 20, 30], [40, 50, 60]])
    shown = "\n".join("# " + line for line in str(reply).splitlines())
    say(shown in brief, f"the example returns\n{shown}")

    for drawn in (figures.WEIGHTS, figures.SHARPENER, figures.EDGES, right):
        say(all((np.abs(t["_weights"] - np.array(drawn)).max((1, 2)) > 0.02).all() for t in tests), f"a filter of the pages is a hidden one: {drawn}")

    solve = _program(after)
    for t, args in enumerate(tests):
        played = system.System(args)
        for g, k in enumerate(args["_weights"]):
            say(np.allclose(solve(lambda x, g=g: played.act(g, x)), k), f"the program of the page after misses filter {g} of test {t}")

    # every rule of the input: the edge is taken, one step past it is refused, and the error names what was wrong
    fresh = lambda: system.System(tests[0])  # noqa: E731
    say(_refused(fresh(), np.full((32, 32), 255)) is None, "32 x 32 pixels of 255 are allowed")
    say(_refused(fresh(), np.zeros((1, 1))) is None, "one pixel of 0 is allowed")
    ok = np.zeros((3, 3))
    for pictures, word in (([ok, ok], "second time"), ([np.zeros((33, 3))], "33 pixels high"), ([np.zeros((3, 33))], "33 wide"),
                           ([ok - 0.5], "is -0.5"), ([ok + 255.5], "is 255.5"), ([ok * np.nan], "is nan"), ([np.zeros((3, 3, 3))], "(3, 3, 3)"),
                           ([None], "2D array"), ([[[1, 2], [3]]], "equal length"), ([[]], "at least one pixel"), ([[["a"]]], "2D array")):
        said = _refused(fresh(), *pictures)
        say(said and word in said, f"a broken rule ({word}) gets the answer {said!r}")
    return out

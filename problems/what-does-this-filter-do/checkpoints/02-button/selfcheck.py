"""What the pages of this step state and no test sees: the kinds of filters, the figures, the numbers and the program of the page after."""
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
    after = (HERE / "after.md").read_text(encoding="utf8")
    system, tests, figures = _load(HERE / "system.py"), _load(HERE / "gen.py").tests(), _load(HERE.parents[1] / "figures.py")
    button = lambda picture, k: system.cut(system.filtered(np.asarray(picture, float), np.asarray(k, float)))  # noqa: E731
    middle = np.arange(9) == 4

    # the brief: the kinds of the four tests, the bounds, the sums
    blur, sharpener, edge, mixed = (t["_weights"] for t in tests)
    say([len(k) for k in (blur, sharpener, edge, mixed)] == [50] * 4, "the page says 200 filters in four tests of 50")
    say((blur >= 0).all(), "a blur has a negative weight")
    flat = sharpener.reshape(-1, 9)
    say((flat[:, ~middle] < 0).all() and (flat[:, middle] > 1).all(), "a sharpener has a large weight in the middle and negative ones all around")
    say(((mixed < 0).any((1, 2)) & (mixed > 0).any((1, 2))).all(), "test 4 has weights of both signs in every filter")
    every = np.concatenate([blur, sharpener, edge, mixed])
    say(every.min() == -3 and every.max() == 3, "the weights reach from -3 to 3, and no further")
    say(np.allclose(every.sum((1, 2)), [1] * 100 + [0] * 50 + [1] * 50), "the weights add up to 1, in an edge filter to 0")

    # its figure: the reply is the picture that was sent, which a filter that changes nothing returns too
    white = np.zeros((3, 3))
    white[1, 1] = 255
    say((button(white, figures.SHARPENER) == white).all(), "the reply of the figure is not the picture")
    say((figures.cut(figures.filtered(white, figures.SHARPENER)) == button(white, figures.SHARPENER)).all(), "figures.py and system.py cut in two ways")
    say(((figures.filtered(white, figures.SHARPENER) != white) == (np.array(figures.SHARPENER) != 0)).all(), "a sum of the figure was not cut")

    # the page after: its program finds every filter within 0.01, and what it says on the way
    solve = _program(after)
    for t, args in enumerate(tests):
        played, seen = system.System(args), []
        for g, k in enumerate(args["_weights"]):
            say(np.abs(solve(lambda x, g=g: played.act(g, x)) - k).max() <= 0.01 + 1e-9, f"the program of the page after misses filter {g} of test {t}")
            gray = np.full((5, 5), 50.0)
            say(button(gray, k)[1:4, 1:4].tolist() == [[0 if t == 2 else 50] * 3] * 3, f"even gray through filter {g} of test {t}")
            for value, sign in ((100, 1), (0, -1)):
                gray[2, 2] = value
                seen.append(system.filtered(gray, k)[1:4, 1:4][::-1, ::-1][sign * k > 0])
        say(np.concatenate(seen).max() <= 200 + 1e-9 and np.concatenate(seen).min() >= 0, f"test {t}: a sum that is read is above 200 or below 0")
    far = [128 + 2.6 * d for d in (127, -128)]
    say([round(v) for v in far] == [458, -205] and "about 458" in after and "about $-205$" in after, f"white and black on 128: {far}")
    say([button(np.full((5, 5), 50) + 50 * (np.arange(25).reshape(5, 5) == 12), k)[2, 2] for k in
         ([[0, 1, 0], [0, w, 0], [0, 1 - w - 1, 0]] for w in (-1, -0.9))] == [0, 5], "with gray 50 and a pixel of 100, weights show down to -1")
    for drawn in (figures.WEIGHTS, figures.SHARPENER, figures.EDGES):
        say((np.abs(every - np.array(drawn)).max((1, 2)) > 0.02).all(), f"a filter of the pages is a hidden one: {drawn}")
    say(figures.SHARPENER[1][1] == 2.6, "the sharpener of the brief has another weight in the middle")
    (_, first), (_, second) = figures.asked(50), figures.asked(-50)
    turned = np.array(figures.EDGES)[::-1, ::-1]
    say((first == np.maximum(turned, 0) * 50).all() and (second == np.maximum(-turned, 0) * 50).all(), "the two replies of the figure")

    # every rule of the input, as in the laboratory version, but with three calls
    fresh, ok = (lambda: system.System(tests[0])), np.zeros((3, 3))
    say(_refused(fresh(), ok, ok, np.full((32, 32), 255)) is None, "three pictures, one of 32 x 32 pixels of 255, are allowed")
    for pictures, word in (([ok] * 4, "fourth time"), ([np.zeros((33, 3))], "33 pixels high"), ([ok - 1], "is -1"), ([ok + 256], "is 256"),
                           ([np.zeros(9)], "(9,)")):
        said = _refused(fresh(), *pictures)
        say(said and word in said, f"a broken rule ({word}) gets the answer {said!r}")
    return out

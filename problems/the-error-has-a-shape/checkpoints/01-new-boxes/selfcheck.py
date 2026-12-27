"""Every number the pages of this step state, and who gets through. No larger model on all the labels does, and nobody who
leaves out too few of the largest errors, once. Those do who took out or repaired the whole group of labels, and also who
got rid of its pull without finding it: by a loss that is not pulled along, by leaving out enough of the largest errors
(more than a tenth), by leaving out again and again, or by a median of near heights. That these pass is accepted: the
next step asks for the cause."""
import importlib.util
import os
import re
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PASS = 0.6


def _load(path):
    spec = importlib.util.spec_from_file_location(f"{HERE.parents[1].name}_{path.stem}".replace("-", "_"), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _program(page, files):
    """Runs the program of the brief beside the file it reads, and returns its variables and what it saved."""
    code, space, home = re.search(r"```python\n(.*?)```", page, re.S).group(1), {}, os.getcwd()
    with tempfile.TemporaryDirectory(prefix="luna-") as folder:
        os.chdir(folder)
        try:
            np.savez("inputs.npz", **files)
            exec(code, space)
            space["data"].close()
            return space, np.load("predictions.npy")
        finally:
            os.chdir(home)


def _fit(columns, labels):
    return np.linalg.lstsq(columns, labels, rcond=None)[0]


def absolute(x, y):
    """The c with the smallest sum of |y - c x|: the median of y / x, weighted by x."""
    order = np.argsort(y / x)
    reached = np.cumsum(x[order]) >= x.sum() / 2
    return float((y / x)[order][np.argmax(reached)])


def errors():
    out = []
    say = lambda ok, what: bool(ok) or out.append(what)  # noqa: E731
    brief, after = ((HERE / f"{name}.md").read_text(encoding="utf8") for name in ("checkpoint", "after"))
    test = _load(HERE / "gen.py").tests()[0]
    boxes, y, new, true = (test[k] for k in ("boxes", "distance", "new_boxes", "_true"))
    x, h, odd = 1 / boxes[:, 0], new[:, 0], boxes[:, 3] == 4
    line = lambda keep, labels=y: float((x[keep] @ labels[keep]) / (x[keep] @ x[keep]))  # noqa: E731
    every = np.ones(len(y), bool)
    off = lambda prediction: float(np.abs(prediction - true).mean())  # noqa: E731

    # the brief: its program, and what came out so far
    ran, saved = _program(brief, {k: v for k, v in test.items() if not k.startswith("_")})
    c, error = ran["c"], ran["error"]
    say(f"# {c:.0f}\n" in brief and f"$c = {c:.0f}$" in after and np.allclose(saved, c / h), f"the program finds c = {c:.0f}")
    say(f"are {off(saved):.1f} m off on average" in brief, f"the program is {off(saved):.2f} m off")
    more = lambda b: np.stack([1 / b[:, 0], 1 / b[:, 1], b[:, 2], np.ones(len(b))], axis=1)  # noqa: E731
    three = off(more(new) @ _fit(more(boxes), y))
    say(f"it is still {three:.1f} m." in brief, f"with width and foot it is {three:.2f} m")
    say([(boxes[:, 3] == q).sum() for q in range(1, 7)] == [100] * 6 and set(new[:, 3]) == set(range(1, 7)), "every day is in both parts")

    # the page after
    right, middle = line(~odd), absolute(x, y)
    say(after.count(f"$c = {right:.0f}$") == 1, f"the labels that fit give c = {right:.0f}")
    say(f"$c = {middle:.0f}$, and its predictions are {off(middle / h):.2f} m off" in after, f"absolute loss: c = {middle:.0f}, {off(middle / h):.2f} m off")
    say((true < c / h).all(), "somebody is further away than the program says")
    say(error[~odd].max() < 0 < error[odd].min() and (error[odd] > 20).sum() > 50, "the two groups of errors are not as the page says")
    say(f"may be only {error[odd].min():.0f} m off, and a good one {-error[~odd].min():.0f} m" in after, f"the wrong labels start at {error[odd].min():.1f} m, the good ones end at {error[~odd].min():.1f} m")
    say(0.95 < x[odd].mean() / x[~odd].mean() < 1.1, "a smaller c does not change the errors of both groups by about the same amount")
    ranked = np.argsort(np.abs(error))
    cut = lambda n: line(ranked[: 600 - n])  # noqa: E731  # fitted again without the n largest errors
    say(f"the largest tenth, and the predictions are {off(cut(60) / h):.2f} m off" in after, f"the largest tenth left out: {off(cut(60) / h):.3f} m off")
    say(f"the largest sixth, and they are {off(cut(100) / h):.2f} m off" in after, f"the largest sixth left out: {off(cut(100) / h):.3f} m off")

    # who must not pass: larger models on all labels, and the largest errors left out once by a recipe
    number = lambda b, k: np.vander(b[:, 0] / 200, k + 1)  # noqa: E731
    fails = {f"powers of the height up to {k}": off(number(new, k) @ _fit(number(boxes, k), y)) for k in range(1, 8)}
    fails |= {"a constant beside c": off(more(new)[:, [0, 3]] @ _fit(more(boxes)[:, [0, 3]], y)), "every column as it is": off(np.c_[new, h * 0 + 1] @ _fit(np.c_[boxes, x * 0 + 1], y))}
    fails |= {f"the largest {q}% left out": off(cut(6 * q) / h) for q in (1, 2, 5, 10)}
    fails |= {f"over {s} standard deviations left out": off(line(np.abs(error) < s * error.std()) / h) for s in (2, 2.5, 3)}
    fails["a constant"] = min(off(np.full(len(h), v)) for v in np.arange(0, 30, 0.1))
    for way, m in fails.items():
        say(m > PASS + 0.15, f"{way}: only {m:.2f} m off")
    # who passes, with room
    def again(s):
        """Fits, leaves out everything over s standard deviations, and so on until nothing changes."""
        keep = every
        while True:
            left = y - line(keep) * x
            new_keep = np.abs(left) < s * left[keep].std()
            if (new_keep == keep).all():
                return line(keep)
            keep = new_keep

    def huber(delta):
        """The squared loss for errors up to delta, the absolute one beyond."""
        v = c
        for _ in range(300):
            w = np.minimum(1, delta / np.maximum(np.abs(y - v * x), 1e-9))
            v = float((w * x @ y) / (w * x @ x))
        return v

    near = np.argsort(np.abs(boxes[:, 0][None] - h[:, None]), axis=1, kind="stable")
    passes = {"day 4 left out": right, "day 4 divided": line(every, np.where(odd, y * 0.3048, y)), "absolute loss": middle, "the median of label times height": float(np.median(y / x)),
              "everything beyond the gap left out": line(error < 2)}
    passes |= {f"the largest {q}% left out": cut(6 * q) for q in (15, 20, 30, 40)} | {"the largest 100 left out": cut(100)}
    passes |= {f"over {s} standard deviations left out, once": line(np.abs(error) < s * error.std()) for s in (1, 1.5)}
    passes |= {f"over {s} standard deviations left out, again and again": again(s) for s in (2, 2.5, 3)}
    passes |= {f"Huber loss, delta {delta} m": huber(delta) for delta in (0.5, 1, 1.35)}
    for way, m in passes.items():
        say(off(m / h) < PASS - 0.05, f"{way}: {off(m / h):.2f} m off")
    for k in (15, 45):
        say(off(np.median(y[near[:, :k]], axis=1)) < PASS, f"median of the {k} nearest heights: {off(np.median(y[near[:, :k]], axis=1)):.2f} m off")
    return out

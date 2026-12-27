"""Figures of the-error-has-a-shape (D-020), drawn from the data of the first step.

One look for one role: gray is the project's first fit, green the right one, blue the labels that fit the rest, orange
those that do not. Nothing about the labels is drawn before the first answer is accepted.
"""
import importlib.util
from functools import lru_cache
from pathlib import Path

import numpy as np

from draw import Graph, canvas, row

GEN = Path(__file__).resolve().parent / "checkpoints" / "01-new-boxes" / "gen.py"
WORDS = {"en": {"error": "error", "boxes": "number of boxes", "height": "height of the box", "height_": "height", "day": "day", "wide": "width", "foot": "foot",
                "first": "the program, $c = {}$", "right": "the right labels, $c = {}$"},
         "vi": {"error": "sai số", "boxes": "số hộp", "height": "chiều cao của hộp", "height_": "chiều cao", "day": "ngày", "wide": "chiều rộng",
                "foot": "chân hộp", "first": "chương trình, $c = {}$", "right": "các nhãn đúng, $c = {}$"}}
COAT, HEAD = "#9aa3b2", "#c3c9d4"


@lru_cache
def data():
    spec = importlib.util.spec_from_file_location("the_error_has_a_shape_gen", GEN)
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    return gen.tests()[0]


def fit(boxes, labels):
    """The project's model: labels = c / height, by least squares."""
    x = 1 / boxes[:, 0]
    return float((x @ labels) / (x @ x))


def odd():
    """Which of the 600 labels are in feet."""
    return data()["boxes"][:, 3] == 4


def fits():
    """The number c of the program, and the one without the odd labels."""
    d = data()
    return fit(d["boxes"], d["distance"]), fit(d["boxes"][~odd()], d["distance"][~odd()])


# ---- the overview

def _person(f, at, tall):
    """Somebody who stands with their feet at (x, y), as high as a box: a head and a coat."""
    x, y = at
    u = tall / 100
    f.polygon([(x - 9 * u, y), (x - 11 * u, y - 45 * u), (x - 17 * u, y - 47 * u), (x - 15 * u, y - 76 * u), (x - 8 * u, y - 83 * u),
               (x + 8 * u, y - 83 * u), (x + 15 * u, y - 76 * u), (x + 17 * u, y - 47 * u), (x + 11 * u, y - 45 * u), (x + 9 * u, y)],
              COAT, opacity=1, stroke=False)
    f.ellipse((x, y - 91 * u), (6.5 * u, 0), (0, 9 * u), HEAD, opacity=1, width=0.5)


def near_and_far(p):
    wide, high, horizon = 460, 236, 84
    f = canvas(wide, high)
    f.polygon([(0, 0), (wide, 0), (wide, horizon), (0, horizon)], "blue", opacity=0.05, stroke=False)
    f.polygon([(0, horizon), (wide, horizon), (wide, high), (0, high)], "gray", opacity=0.10, stroke=False)
    f.polygon([(250, horizon), (262, horizon), (430, high), (30, high)], "gray", opacity=0.14, stroke=False)
    for x, metres in ((150, 5), (292, 10)):
        tall = 720 / metres                                     # a box as high as the person is, seen from 1.45 m above the ground
        feet = horizon + tall * 1.45 / 1.70
        _person(f, (x, feet), tall)
        f.window((x - 0.2 * tall, feet - tall), (x + 0.2 * tall, feet), "blue", width=2)
        f.note((x, feet), f"{metres} m", "ink", offset=(0, 14))
    f.polygon([(0.5, 0.5), (wide - 0.5, 0.5), (wide - 0.5, high - 0.5), (0.5, high - 0.5)], "gray", opacity=0, width=1)
    return f


# ---- the first brief

def one_box(p, lang="en"):
    """One person in the frame of an image, with the three numbers of the box around them."""
    w = WORDS[lang]
    wide, high = 400, 226
    left, right, top, x, foot, tall = 84, wide - 16, 12, 236, 186, 128
    f = canvas(wide, high)
    f.polygon([(left, top), (right, top), (right, high - 8), (left, high - 8)], "gray", opacity=0.07, width=1)
    _person(f, (x, foot), tall)
    a, b, head = x - 0.2 * tall, x + 0.2 * tall, foot - tall
    f.window((a, head), (b, foot), "blue", width=2)
    f.segment((left, foot), (a, foot), "gray", width=1.2, dashed=True)

    def span(p0, p1, name, offset, anchor):
        mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
        f.arrow(mid, p0, "ink", width=1.4)
        f.arrow(mid, p1, "ink", width=1.4)
        f.note(mid, name, "ink", offset=offset, anchor=anchor)

    span((b + 14, head), (b + 14, foot), w["height_"], (9, 0), "start")
    span((a, head - 12), (b, head - 12), w["wide"], (0, -13), "middle")
    f.arrow((left - 14, top), (left - 14, foot), "ink", width=1.4)          # the foot is counted from the top row down
    f.segment((left - 20, top), (left - 8, top), "ink", width=1.4)
    f.note((left - 14, (top + foot) / 2), w["foot"], "ink", offset=(-9, 0), anchor="end")
    return f


# ---- histograms of errors

def _histogram(groups, edges, size, lang, xticks, top, step):
    """How many errors fall between each two edges, for each (errors, colour); a dashed line where the error is 0."""
    counts = [np.histogram(errors, edges)[0] for errors, _ in groups]
    assert all(c.sum() == len(errors) for c, (errors, _) in zip(counts, groups)), "an error lies outside the figure"
    assert (sum((c > 0).astype(int) for c in counts) <= 1).all(), "two groups share a column"
    f = Graph((edges[0], edges[-1]), (0, top), size, names=(WORDS[lang]["error"], WORDS[lang]["boxes"]), xticks=xticks,
              yticks=range(0, top, step), lines=False)
    for c, (_, color) in zip(counts, groups):
        some = np.flatnonzero(c)
        a, b = int(some[0]), int(some[-1]) + 1                               # no line along the axis where a group has no error
        f.histogram(list(edges[a:b + 1]), c[a:b].tolist(), color)
    f.segment((0, 0), (0, top), "ink", width=1.2, dashed=True)
    return f


def _of_labels(c, lang, **kw):
    d = data()
    e = d["distance"] - c / d["boxes"][:, 0]
    return _histogram([(e[~odd()], "blue"), (e[odd()], "orange")], range(-18, 59, 2), (520, 170), lang, range(-10, 51, 10), **kw)


def errors(p, lang="en"):
    """The errors of the program on the labels."""
    return _of_labels(fits()[0], lang, top=140, step=50)


def errors_now(p, lang="en"):
    """The same with the right c."""
    return _of_labels(fits()[1], lang, top=300, step=100)


def before_and_after(p, lang="en"):
    """The errors on the new boxes, true distance minus prediction, with the two numbers c."""
    d, w = data(), WORDS[lang]
    panels = [_histogram([(d["_true"] - c / d["new_boxes"][:, 0], color)], [k / 2 for k in range(-30, 9)], (285, 150), lang, (-15, -10, -5, 0), 170, 50)
              for c, color in zip(fits(), ("gray", "green"))]
    return row(*panels, captions=[w[k].format(f"{c:.0f}") for k, c in zip(("first", "right"), fits())])


# ---- after the last step

def _clouds(x, span, name, xticks, size, lang):
    d = data()
    e = d["distance"] - fits()[0] / d["boxes"][:, 0]
    f = Graph(span, (-18, 50), size, names=(name, WORDS[lang]["error"]), xticks=xticks, yticks=(-10, 0, 10, 20, 30, 40, 50))
    for at, v, wrong in zip(x.tolist(), e.tolist(), odd()):
        f.point((at, v), color="orange" if wrong else "blue", r=0.7)
    return f


def two_columns(p, lang="en"):
    """The project's errors against a column that does not part the clouds, and against the one that does."""
    b, w = data()["boxes"], WORDS[lang]
    aside = (np.arange(len(b)) * 0.618034) % 1 * 0.6 - 0.3     # spreads the dots of a day, evenly
    return row(_clouds(b[:, 0], (0, 540), w["height"], (0, 100, 200, 300, 400, 500), (285, 210), lang),
               _clouds(b[:, 3] + aside, (0.5, 6.5), w["day"], range(1, 7), (285, 210), lang))

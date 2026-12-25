"""Figure of average-precision (D-020, D-022). The problem has no variants: the function gets p = None.

`area_under_the_envelope` is the Example of the statement at t = 0.5: precision against recall after each
detection of the ranking (ink, numbered by rank), the envelope p(r) over it and the area under it (green),
cut into the strips that the Example adds up.
"""
from draw import Plane

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {
    "en": {"recall": "recall", "precision": "precision"},
    "vi": {"recall": "recall", "precision": "precision"},  # the concept keeps both words too
}

HITS = [True, False, True, True, False]  # the Example's detections down the ranking, at t = 0.5
OBJECTS = 4


def _curve():
    """(recall, precision) after each detection of the ranking."""
    found, out = 0, []
    for k, hit in enumerate(HITS, 1):
        found += hit
        out.append((found / OBJECTS, found / k))
    return out


def _strips(curve):
    """(left, right, height) of each flat piece of the envelope above 0."""
    out, left = [], 0.0
    for r in sorted({r for r, _ in curve}):
        height = max(p for s, p in curve if s >= r)
        if out and out[-1][2] == height:
            out[-1] = (out[-1][0], r, height)
        else:
            out.append((left, r, height))
        left = r
    return out


def area_under_the_envelope(p, lang="en"):
    words = WORDS[lang]
    curve = _curve()
    strips = _strips(curve)
    f = Plane(x=(-0.12, 1.24), y=(-0.1, 1.16), scale=290, pad=4)
    for k, name in enumerate(["0", "1/4", "1/2", "3/4", "1"]):
        v = k / 4
        f.segment((v, 0), (v, 1), "#e8eaee", width=1)
        f.segment((0, v), (1, v), "#e8eaee", width=1)
        f.note((v, 0), name, offset=(0, 15))
        if k:
            f.note((0, v), name, offset=(-8, 0), anchor="end")
    f.arrow((0, 0), (1.1, 0), "gray", width=1.2)
    f.arrow((0, 0), (0, 1.1), "gray", width=1.2)
    f.note((1.1, 0), words["recall"], offset=(0, -13))
    f.note((0, 1.1), words["precision"], offset=(9, 0), anchor="start")

    outline = []
    for left, right, height in strips:
        f.polygon([(left, 0), (right, 0), (right, height), (left, height)], "green", opacity=0.14, stroke=False)
        f.label(((left + right) / 2, 0.25), f"{(right - left) * height:g}", "green")
        outline += [(left, height), (right, height)]
    outline.append((strips[-1][1], 0))
    for a, b in zip(outline, outline[1:]):
        f.segment(a, b, "green", width=5)
    left, right, height = strips[-1]
    f.label(((left + right) / 2, height), "p(r)", "green", offset=(0, -15))

    for a, b in zip(curve, curve[1:]):
        f.segment(a, b, "ink", width=1.4)
    for k, at in enumerate(curve, 1):
        f.point(at, r=9, hollow=True)
        f.note(at, str(k), "ink")
    return f

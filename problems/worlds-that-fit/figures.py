"""The figure of worlds-that-fit (D-020). The problem has no variants: it gets p = None.

Orange is what was seen, green what is asked, gray the rest. It draws the story of the Example, with its chances and what was
seen, and no result.
"""
from draw import canvas

WORDS = {
    "en": {"width": 560, "fog": "0 fog", "a": "1 camera A misses", "b": "2 camera B misses", "alone": "chance 0.2", "out": "chance 0.05 if there is no fog",
           "in": "chance 0.6 if there is fog", "out b": "chance 0.1 if there is no fog", "in b": "chance 0.5 if there is fog", "seen": "you saw: true", "asked": "how likely?"},
    "vi": {"width": 600, "fog": "0 sương mù", "a": "1 camera A bỏ sót", "b": "2 camera B bỏ sót", "alone": "xác suất 0.2", "out": "xác suất 0.05 nếu không có sương mù",
           "in": "xác suất 0.6 nếu có sương mù", "out b": "xác suất 0.1 nếu không có sương mù", "in b": "xác suất 0.5 nếu có sương mù",
           "seen": "bạn đã thấy: đúng", "asked": "khả năng bao nhiêu?"},
}


def story(p, lang="en"):
    """Fog and two cameras as dots and arrows: beside each dot its chances, by the state of its cause."""
    W = WORDS.get(lang, WORDS["en"])
    f = canvas(W["width"], 150)
    fog, a, b = (86, 75), (264, 34), (264, 116)
    for end in (a, b):
        dx, dy = end[0] - fog[0], end[1] - fog[1]
        n = (dx * dx + dy * dy) ** 0.5
        f.arrow((fog[0] + 13 * dx / n, fog[1] + 13 * dy / n), (end[0] - 13 * dx / n, end[1] - 13 * dy / n), "gray", width=1.8)
    for at, color in ((fog, "gray"), (a, "orange"), (b, "green")):
        f.point(at, color=color, r=8)
    f.note((fog[0] - 16, fog[1] - 8), W["fog"], "ink", anchor="end")
    f.note((fog[0] - 16, fog[1] + 9), W["alone"], "gray", anchor="end")
    for (x, y), name, state, color, one, two in ((a, "a", "seen", "orange", "out", "in"), (b, "b", "asked", "green", "out b", "in b")):
        f.note((x + 16, y - 8), W[name], "ink", anchor="start")
        f.note((x + 16, y + 9), W[state], color, anchor="start")
        f.note((x + 136, y - 8), W[one], "gray", anchor="start")
        f.note((x + 136, y + 9), W[two], "gray", anchor="start")
    return f

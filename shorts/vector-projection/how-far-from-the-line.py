"""The distance from a point to a line, from two lengths."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 10


def make(rng):
    a, b, c = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17), (12, 16, 20)][int(rng.integers(6))]
    if rng.random() < 0.5:
        a, b = b, a
    return {"v": c, "along": a, "far": b, "gap": c - a, "added": c + a}


def check(p):
    import numpy as np

    # the tip of v above the x axis, and the nearest of many points of the axis
    height = p["v"] * np.sin(np.arccos(p["along"] / p["v"]))
    x = np.linspace(-30, 30, 60001)
    assert np.isclose(np.hypot(x - p["along"], height).min(), p["far"], atol=1e-6)


ASK = {
    "en": "The vector $v$ has length {{ v }}. Its projection onto a line through the origin has length {{ along }}. How far is the tip of $v$ from the line?",
    "vi": "Vectơ $v$ có độ dài {{ v }}. Hình chiếu của nó lên một đường thẳng qua gốc toạ độ có độ dài {{ along }}. Đầu mút của $v$ cách đường thẳng bao xa?",
}
ANSWER = "far"
SLIPS = [
    ("gap", {"en": "The difference of the lengths is not the length of the difference. The two parts of $v$ meet at a right angle.", "vi": "Hiệu của hai độ dài không phải là độ dài của hiệu. Hai phần của $v$ vuông góc với nhau."}),
    ("along", {"en": "That is the part along the line. The distance is the length of the other part.", "vi": "Đó là phần dọc theo đường thẳng. Khoảng cách là độ dài của phần kia."}),
]
WHY = {
    "en": "The distance is the length of the rest $r = v - p$. The parts $p$ and $r$ are at a right angle, so ${{ along }}^2 + \\lVert r \\rVert^2 = {{ v }}^2$, and $\\lVert r \\rVert = {{ far }}$.",
    "vi": "Khoảng cách là độ dài của phần còn lại $r = v - p$. Hai phần $p$ và $r$ vuông góc với nhau, nên ${{ along }}^2 + \\lVert r \\rVert^2 = {{ v }}^2$, và $\\lVert r \\rVert = {{ far }}$.",
}
HINTS = [
    {"en": "Draw $v$, its projection, and the piece that joins their tips. What angle does that piece make with the line?",
     "vi": "Vẽ $v$, hình chiếu của nó và đoạn nối hai đầu mút của chúng. Đoạn đó tạo với đường thẳng góc bao nhiêu?"},
    {"en": "It is a right angle, so $v$ is the longest side of a right triangle. Use Pythagoras for the missing side.",
     "vi": "Đó là góc vuông, nên $v$ là cạnh dài nhất của một tam giác vuông. Dùng Pythagoras để tìm cạnh còn thiếu."},
]

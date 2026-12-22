"""The line of code that breaks the distance from a point to a line."""
KIND = "line"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 7

RIGHT_CODE = ["e = B - A", "w = Q - A", "p = (w @ e) / (e @ e) * e", "dist = np.linalg.norm(w - p)"]
BUGS = [
    (0, "e = B"), (1, "w = Q"), (1, "w = Q - e"),
    (2, "p = (w @ e) / np.linalg.norm(e) * e"), (2, "p = (w @ e) / (w @ w) * e"),
    (3, "dist = np.linalg.norm(p)"), (3, "dist = np.linalg.norm(w) - np.linalg.norm(p)"),
]


def make(rng):
    bad, line = BUGS[int(rng.integers(len(BUGS)))]
    return {"lines": [line if k == bad else c for k, c in enumerate(RIGHT_CODE)], "bad": bad, "fixed": RIGHT_CODE[bad]}


def check(p):
    import numpy as np

    A, B, Q = np.array([2.0, 1, -1]), np.array([4.0, 2, 1]), np.array([1.0, 5, 3])

    def dist(lines):
        scope = {"np": np, "A": A, "B": B, "Q": Q}
        exec("\n".join(lines), scope)
        return scope["dist"]

    # the nearest of many points of the line
    want = min(np.linalg.norm(A + t * (B - A) - Q) for t in np.linspace(-5, 5, 100001))
    assert not np.isclose(dist(p["lines"]), want, atol=1e-3)
    assert np.isclose(dist([p["fixed"] if k == p["bad"] else c for k, c in enumerate(p["lines"])]), want, atol=1e-6)


ASK = {
    "en": "This should compute the distance from the point `Q` to the line through the points `A` and `B`. `@` is the dot product. Which line has the bug?",
    "vi": "Đoạn này phải tính khoảng cách từ điểm `Q` tới đường thẳng đi qua hai điểm `A` và `B`. `@` là tích vô hướng. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {
    "en": "It should be `{{ fixed }}`. {% if bad < 2 %}Measure from $A$: the line runs along $B - A$, and the point sits at $Q - A$.{% elif bad == 2 %}The shadow of $w$ on $e$ is $(w \\cdot e)/(e \\cdot e)$ times $e$.{% else %}The distance is the length of the part of $w$ away from the line.{% endif %}",
    "vi": "Dòng đúng là `{{ fixed }}`. {% if bad < 2 %}Hãy tính mọi thứ từ $A$: đường thẳng có hướng $B - A$, và điểm nằm ở $Q - A$.{% elif bad == 2 %}Bóng của $w$ trên $e$ bằng $(w \\cdot e)/(e \\cdot e)$ nhân với $e$.{% else %}Khoảng cách là độ dài phần của $w$ vuông góc với đường thẳng.{% endif %}",
}
HINTS = [
    {"en": "Draw the line, $Q$ and the shadow. For each line of code, say what arrow or length it should give.",
     "vi": "Vẽ đường thẳng, điểm $Q$ và cái bóng. Với mỗi dòng code, hãy nói nó phải cho ra mũi tên hay độ dài nào."},
    {"en": "Compare with this: both arrows start at $A$, the shadow is $\\frac{w \\cdot e}{e \\cdot e}\\,e$, and the distance is the length of what remains of $w$.",
     "vi": "So với điều này: cả hai mũi tên xuất phát từ $A$, cái bóng là $\\frac{w \\cdot e}{e \\cdot e}\\,e$, khoảng cách là độ dài phần còn lại của $w$."},
]

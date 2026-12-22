"""How large a dot product can get for two given lengths."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        m, n = [int(v) for v in rng.choice([2, 3, 4, 5, 6], 2, replace=False)]
        if m * n - 1 < m + n + 1:
            continue
        side, other = [int(v) for v in rng.choice([-1, 1], 2)]
        between = int(rng.integers(m + n + 1, m * n))
        return {"m": m, "n": n, "top": m * n, "right": side * (m * n + int(rng.integers(1, 4))), "end": -side * m * n, "between": other * between,
                "same": side < 0, "wider": other > 0}


def check(p):
    import numpy as np

    # turn one arrow through every angle and see which values come up
    t = np.linspace(0, np.pi, 200001)
    reached = p["m"] * p["n"] * np.cos(t)
    hit = lambda v: np.abs(reached - v).min() < 1e-3  # noqa: E731
    assert not hit(p["right"]) and hit(p["end"]) and hit(p["between"]) and hit(0)
    assert len({p["right"], p["end"], p["between"], 0}) == 4


ASK = {
    "en": "$\\lVert a \\rVert = {{ m }}$ and $\\lVert b \\rVert = {{ n }}$, and both can point in any direction. Which of these can $a \\cdot b$ never be?",
    "vi": "$\\lVert a \\rVert = {{ m }}$ và $\\lVert b \\rVert = {{ n }}$, còn hướng của chúng thế nào cũng được. $a \\cdot b$ không bao giờ bằng số nào sau đây?",
}
RIGHT = "${{ right }}$"
WRONG = [
    ("${{ end }}$", {"en": "This happens when the two point {% if same %}the same way{% else %}in opposite directions{% endif %}: the cosine is ${{ 1 if same else -1 }}$.", "vi": "Số này xảy ra khi hai vectơ {% if same %}cùng hướng{% else %}ngược hướng{% endif %}: cosin bằng ${{ 1 if same else -1 }}$."}),
    ("${{ between }}$", {"en": "Its size is under {{ top }}, so some angle gives it.{% if wider %} The limit is the product of the lengths, not their sum.{% else %} A dot product may be negative.{% endif %}", "vi": "Độ lớn của nó dưới {{ top }}, nên có một góc cho ra số này.{% if wider %} Giới hạn là tích của hai độ dài, không phải tổng.{% else %} Tích vô hướng có thể âm.{% endif %}"}),
    ("$0$", {"en": "This happens at a right angle, whatever the lengths.", "vi": "Số này xảy ra khi hai vectơ vuông góc, dù chúng dài bao nhiêu."}),
]
WHY = {
    "en": "$a \\cdot b = \\lVert a \\rVert \\, \\lVert b \\rVert \\cos\\theta$, and a cosine lies between $-1$ and $1$. So $a \\cdot b$ lies between $-{{ top }}$ and ${{ top }}$.",
    "vi": "$a \\cdot b = \\lVert a \\rVert \\, \\lVert b \\rVert \\cos\\theta$, mà cosin nằm giữa $-1$ và $1$. Nên $a \\cdot b$ nằm giữa $-{{ top }}$ và ${{ top }}$.",
}
HINTS = [
    {"en": "The lengths are fixed and only the angle changes. How large and how small can $a \\cdot b$ get?",
     "vi": "Hai độ dài cố định, chỉ góc thay đổi. $a \\cdot b$ lớn nhất và nhỏ nhất là bao nhiêu?"},
    {"en": "$a \\cdot b = {{ m }} \\cdot {{ n }} \\cdot \\cos\\theta$, and a cosine never leaves the range from $-1$ to $1$.",
     "vi": "$a \\cdot b = {{ m }} \\cdot {{ n }} \\cdot \\cos\\theta$, mà cosin không bao giờ ra ngoài khoảng từ $-1$ đến $1$."},
]

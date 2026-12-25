"""The bar that has the given central moments, as pictures."""
from draw import bitmap

KIND = "choice"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

SIZE = 7
#: kind: the condition, and what is true of such a bar
KINDS = {
    "flat": (r"\mu_{20} > \mu_{02}", r"\mu_{11} = 0", r"This bar is wide and low: $x$ varies more than $y$, so $\mu_{20} > \mu_{02}$, and $\mu_{11} = 0$.",
             r"Thanh này rộng và thấp: $x$ thay đổi nhiều hơn $y$, nên $\mu_{20} > \mu_{02}$, còn $\mu_{11} = 0$."),
    "upright": (r"\mu_{20} < \mu_{02}", r"\mu_{11} = 0", r"This bar is tall and narrow: $y$ varies more than $x$, so $\mu_{20} < \mu_{02}$, and $\mu_{11} = 0$.",
                r"Thanh này cao và hẹp: $y$ thay đổi nhiều hơn $x$, nên $\mu_{20} < \mu_{02}$, còn $\mu_{11} = 0$."),
    "down": (r"\mu_{20} = \mu_{02}", r"\mu_{11} > 0", r"This bar goes down to the right: $x$ and $y$ grow together, so $\mu_{11} > 0$.",
             r"Thanh này đi xuống về bên phải: $x$ và $y$ cùng tăng, nên $\mu_{11} > 0$."),
    "up": (r"\mu_{20} = \mu_{02}", r"\mu_{11} < 0", r"This bar goes up to the right: $y$ falls while $x$ grows, so $\mu_{11} < 0$.",
           r"Thanh này đi lên về bên phải: $x$ tăng thì $y$ giảm, nên $\mu_{11} < 0$."),
}


def bar(kind, long, thick, top, left):
    """A bar in a SIZE x SIZE mask; a slanted one is a band around the diagonal of a square."""
    m = [[0] * SIZE for _ in range(SIZE)]
    for i in range(long):
        for j in range(long):
            on = {"flat": i < thick, "upright": j < thick, "down": abs(i - j) < thick, "up": abs(long - 1 - i - j) < thick}[kind]
            if on:
                m[top + i][left + j] = 1
    return m


def make(rng):
    kind = str(rng.choice(list(KINDS)))
    order = [kind, *(k for k in KINDS if k != kind)]
    long, thick = int(rng.integers(5, 7)), int(rng.integers(1, 3))
    top, left = [int(v) for v in rng.integers(0, SIZE - long + 1, 2)]
    return {"first": KINDS[kind][0], "second": KINDS[kind][1], "pictures": [bar(k, long, thick, top, left) for k in order],
            "en": [KINDS[k][2] for k in order], "vi": [KINDS[k][3] for k in order]}


def check(p):
    import numpy as np

    def fits(m):
        i, j = np.nonzero(np.array(m))
        spread = np.cov(np.stack([j, i]))  # x first; the moments divided by N - 1, so the same signs
        d, s = round(spread[0, 0] - spread[1, 1], 9), round(spread[0, 1], 9)
        first = {">": d > 0, "<": d < 0, "=": d == 0}[p["first"].split()[1]]
        return first and {">": s > 0, "<": s < 0, "=": s == 0}[p["second"].split()[1]]

    assert [bool(fits(m)) for m in p["pictures"]] == [True, False, False, False]


def figures(p, lang):
    return {f"r{k}": bitmap(m, cell=16) for k, m in enumerate(p["pictures"])}


ASK = {
    "en": r"""For the white pixels, $x$ is the column and $y$ the row, counted downwards. With the centroid $(c_x, c_y)$:

$$\mu_{20} = \sum (x - c_x)^2, \quad \mu_{02} = \sum (y - c_y)^2, \quad \mu_{11} = \sum (x - c_x)(y - c_y)$$

Which shape has ${{ first }}$ and ${{ second }}$?""",
    "vi": r"""Với mỗi điểm ảnh trắng, $x$ là cột và $y$ là hàng, đếm từ trên xuống. Gọi trọng tâm (centroid) là $(c_x, c_y)$:

$$\mu_{20} = \sum (x - c_x)^2, \quad \mu_{02} = \sum (y - c_y)^2, \quad \mu_{11} = \sum (x - c_x)(y - c_y)$$

Hình nào có ${{ first }}$ và ${{ second }}$?""",
}
RIGHT = "![](figure:r0)"
WRONG = [("![](figure:r%d)" % k, {"en": "{{ en[%d] }}" % k, "vi": "{{ vi[%d] }}" % k}) for k in (1, 2, 3)]
WHY = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}
HINTS = [
    {"en": r"$\mu_{20}$: spread across. $\mu_{02}$: spread down.", "vi": r"$\mu_{20}$: độ trải ngang. $\mu_{02}$: độ trải dọc."},
    {"en": r"$\mu_{11}$: as $x$ grows, where does $y$ go?", "vi": r"$\mu_{11}$: khi $x$ tăng thì $y$ đi đâu?"},
]

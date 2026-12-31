"""The bar that has the given central moments, as pictures."""
from draw import bitmap

KIND = "choice"
SECONDS = 30
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SIZE = 7
# How each bar's shape affects its central moments.
KINDS = {
    "flat": (r"This bar is wide and low: $x$ varies more than $y$, so $\mu_{20} > \mu_{02}$, and $\mu_{11} = 0$.",
             r"Thanh này rộng và thấp: $x$ thay đổi nhiều hơn $y$, nên $\mu_{20} > \mu_{02}$, còn $\mu_{11} = 0$."),
    "upright": (r"This bar is tall and narrow: $y$ varies more than $x$, so $\mu_{20} < \mu_{02}$, and $\mu_{11} = 0$.",
                r"Thanh này cao và hẹp: $y$ thay đổi nhiều hơn $x$, nên $\mu_{20} < \mu_{02}$, còn $\mu_{11} = 0$."),
    "down": (r"This bar goes down to the right: $x$ and $y$ grow together, so $\mu_{11} > 0$.",
             r"Thanh này đi xuống về bên phải: $x$ và $y$ cùng tăng, nên $\mu_{11} > 0$."),
    "up": (r"This bar goes up to the right: $y$ falls while $x$ grows, so $\mu_{11} < 0$.",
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
    pictures = [bar(k, long, thick, top, left) for k in order]
    points = [(x, y) for y, row in enumerate(pictures[0]) for x, on in enumerate(row) if on]
    n = len(points)
    cx = sum(x for x, _ in points) / n
    cy = sum(y for _, y in points) / n
    moments = [sum((x - cx) ** 2 for x, _ in points),
               sum((y - cy) ** 2 for _, y in points),
               sum((x - cx) * (y - cy) for x, y in points)]
    return {"moments": moments, "pictures": pictures,
            "en": [KINDS[k][0] for k in order], "vi": [KINDS[k][1] for k in order]}


def check(p):
    import numpy as np

    def fits(m):
        i, j = np.nonzero(np.array(m))
        cov = np.cov(np.stack([j, i]), bias=True) * len(i)
        return np.allclose([cov[0, 0], cov[1, 1], cov[0, 1]], p["moments"])

    assert [bool(fits(m)) for m in p["pictures"]] == [True, False, False, False]


def figures(p, lang):
    return {f"r{k}": bitmap(m, cell=16) for k, m in enumerate(p["pictures"])}


ASK = {
    "en": r"Which white shape has centered moments $\mu_{20} = {{ moments[0] | num }},\ \mu_{02} = {{ moments[1] | num }},\ \mu_{11} = {{ moments[2] | num }}$? The $x$ axis points right and $y$ points down.",
    "vi": r"Hình trắng nào có các momen trung tâm $\mu_{20} = {{ moments[0] | num }},\ \mu_{02} = {{ moments[1] | num }},\ \mu_{11} = {{ moments[2] | num }}$? Trục $x$ hướng sang phải, trục $y$ hướng xuống.",
}
RIGHT = "![](figure:r0)"
WRONG = [("![](figure:r%d)" % k, {"en": "{{ en[%d] }}" % k, "vi": "{{ vi[%d] }}" % k}) for k in (1, 2, 3)]
WHY = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}


HINTS = [
    {"en": "Compare horizontal and vertical spread, then tilt.", "vi": "So độ trải theo hai trục, rồi xét hướng nghiêng."},
]

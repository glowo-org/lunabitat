"""A combination read off a picture of two arrows and a target."""
from draw import Plane
from shorts import mix

KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        # off the axes, where their names would sit on the axis lines
        a1 = [int(rng.integers(1, 4)), int(rng.choice([-1, 1]))]
        a2 = [int(rng.choice([-1, 1])), int(rng.integers(1, 3))]
        c = [int(v) for v in rng.choice([-2, -1, 1, 2], 2)]
        if a1[0] * a2[1] - a1[1] * a2[0] < 2 or c[0] == c[1]:
            continue
        at = lambda x, y: [x * u + y * v for u, v in zip(a1, a2)]  # noqa: E731
        options = [c, [c[1], c[0]], [c[0], -c[1]], [-c[0], c[1]]]
        points = [at(*o) for o in options]
        if len({tuple(o) for o in options}) == 4 and max(map(abs, points[0])) <= 5:
            return {"a1": a1, "a2": a2, "b": points[0], "weights": options,
                    "texts": [mix((x, "a_1"), (y, "a_2")) for x, y in options]}


def check(p):
    hits = [[c * u + d * v for u, v in zip(p["a1"], p["a2"])] == p["b"] for c, d in p["weights"]]
    assert hits == [True, False, False, False]


def figures(p, lang):
    reach = [p["a1"], p["a2"], p["b"], [-2, -1], [2, 2]]
    lo = [min(v[i] for v in reach) - 1 for i in (0, 1)]
    hi = [max(v[i] for v in reach) + 1 for i in (0, 1)]
    f = Plane(x=(lo[0], hi[0]), y=(lo[1], hi[1]), scale=34)
    f.grid()
    f.axes()
    f.vector(p["a1"], color="blue", label="a_1")
    f.vector(p["a2"], color="orange", label="a_2")
    f.point(p["b"], color="green", r=5)
    f.label(p["b"], "b", "green", **f.place(p["b"], "b", [([0, 0], p["a1"]), ([0, 0], p["a2"])]))
    return {"arrows": f}


ASK = {"en": "![](figure:arrows)\n\nWhich combination of the two arrows ends at $b$?", "vi": "![](figure:arrows)\n\nTổ hợp nào của hai mũi tên kết thúc ở $b$?"}
RIGHT = "${{ texts[0] }}$"
WRONG = [
    ("${{ texts[1] }}$", {"en": "Right numbers, wrong arrows.", "vi": "Đúng số, nhưng sai mũi tên."}),
    ("${{ texts[2] }}$", {"en": "Along $a_2$ you have to walk the other way.", "vi": "Dọc theo $a_2$, bạn phải đi theo chiều ngược lại."}),
    ("${{ texts[3] }}$", {"en": "Along $a_1$ you have to walk the other way.", "vi": "Dọc theo $a_1$, bạn phải đi theo chiều ngược lại."}),
]
WHY = {
    "en": "Walk it: ${{ weights[0][0] }}$ along $a_1$, then ${{ weights[0][1] }}$ along $a_2$. A negative number means walking against the arrow.",
    "vi": "Thử đi: ${{ weights[0][0] }}$ bước dọc theo $a_1$, rồi ${{ weights[0][1] }}$ bước dọc theo $a_2$. Số âm nghĩa là đi ngược chiều mũi tên.",
}
HINTS = [
    {"en": "Walk from the origin to $b$, using only whole steps along $a_1$ and $a_2$. A step against an arrow counts as negative.", "vi": "Đi từ gốc toạ độ tới $b$, chỉ bằng những bước trọn vẹn dọc theo $a_1$ và $a_2$. Bước ngược chiều mũi tên tính là âm."},
    {"en": "Take one or two steps along $a_1$, forwards or backwards, until $b$ lies exactly in the direction of $a_2$ or against it. Then count the steps along $a_2$.", "vi": "Đi một hoặc hai bước dọc theo $a_1$, xuôi hay ngược, cho tới khi $b$ nằm đúng theo hướng của $a_2$ hoặc ngược hướng đó. Rồi đếm số bước dọc theo $a_2$."},
]

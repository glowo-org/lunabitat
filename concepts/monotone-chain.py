"""monotone-chain: the convex hull by one sort and two sweeps with a stack."""
from draw import Plane, row

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Andrew's monotone chain", "vi": "Thuật toán chuỗi đơn điệu của Andrew (monotone chain)"}
ALSO = ["Andrew's algorithm"]

TEXT = {
    "en": r"""**Andrew's monotone chain** finds the convex hull of a set of points, the outline of a rubber band stretched around them.

1. Sort the points by $x$, and by $y$ where $x$ is equal.
2. Sweep from left to right for the bottom half, with the corners so far on a stack. Before you add a point $c$, look at $a$ and $b$, the last two on the stack. If $a, b, c$ is not a [left turn](concept:turn-direction), drop $b$ and look again, while two are left.
3. Sweep from right to left for the top half, by the same rule.
4. Join the halves. Each ends where the other starts: keep those two points once.

![One step along the bottom: $c$ is the new point.](figure:one_step)

**Cost.** A sweep adds each point once and drops it at most once, which is $O(N)$. The sort costs more: $O(N \log N)$, however many corners the hull has.""",
    "vi": r"""**Thuật toán chuỗi đơn điệu của Andrew (monotone chain)** tìm bao lồi (convex hull) của một tập điểm, tức là đường viền của sợi dây thun căng quanh chúng.

1. Sắp xếp các điểm theo $x$, nếu $x$ bằng nhau thì theo $y$.
2. Quét từ trái sang phải để dựng nửa dưới, giữ các đỉnh đã có trong một ngăn xếp (stack). Trước khi thêm điểm $c$, xét $a$ và $b$, hai điểm trên cùng của ngăn xếp. Nếu $a, b, c$ không phải là [rẽ trái](concept:turn-direction) thì bỏ $b$ rồi xét lại, chừng nào còn đủ hai điểm.
3. Quét từ phải sang trái để dựng nửa trên, theo cùng quy tắc.
4. Nối hai nửa. Nửa này kết thúc ở chỗ nửa kia bắt đầu, nên hai điểm chung đó chỉ giữ một lần.

![Một bước khi quét nửa dưới: $c$ là điểm mới.](figure:one_step)

**Chi phí.** Mỗi lần quét thêm mỗi điểm một lần và bỏ nó nhiều nhất một lần, nên tốn $O(N)$. Bước sắp xếp tốn hơn: $O(N \log N)$, dù bao lồi có bao nhiêu đỉnh.""",
}

WORDS = {
    "en": ("right turn at $b$", "$b$ is dropped"),
    "vi": ("rẽ phải tại $b$", "$b$ bị bỏ"),
}


def figures(p, lang):
    """The sweep meets c: the turn at b is a right turn, so b goes."""
    s, a, b, c = (0, 0), (1, 3), (4, 3), (6, 5)
    dropped = [(2, 1), (3, 0), (3, 2)]  # earlier in this sweep

    def base():
        f = Plane(x=(-0.6, 6.4), y=(-0.5, 5.9), y_down=True, scale=21, pad=4)
        for q in dropped:
            f.point(q, color="gray", r=2.8)
        f.segment(s, a, "green", width=2.2)
        return f

    before, after = base(), base()
    before.arrow(a, b, "blue", width=2.4)
    before.arrow(b, c, "orange", width=2.4)
    before.segment(b, (6.2, 3), "gray", width=1.2, dashed=True)
    before.turn_arrow(b, 1.4, 0, 45, "gray", width=1.4)
    after.segment(a, c, "green", width=2.2)
    for f in (before, after):
        for q in (s, a, c):
            f.point(q, color="green", r=4)
        f.point(b, color="red", r=4)
        f.label(a, "a", offset=(-9, 9))
        f.label(b, "b", "red", offset=(0, -14))
        f.label(c, "c", offset=(0, 14))
    return {"one_step": row(before, after, between="→", gap=36, captions=WORDS[lang])}

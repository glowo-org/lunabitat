"""lower-envelope-of-parabolas: which of many parabolas of one shape is lowest at each place, found in one sweep with a stack."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Lower envelope of parabolas", "vi": "Đường bao dưới của các parabol (lower envelope)"}
ALSO = ["lower envelope", "Felzenszwalb-Huttenlocher algorithm", "generalized distance transform"]

TEXT = {
    "en": r"""The **lower envelope** of many curves is, at each $x$, the height of the lowest one. Here: parabolas of one shape, $(x - p)^2 + h$ (foot at $p$, lifted by $h$).

![Green: the lower envelope. The red parabola is nowhere the lowest. Those with feet 4 and 7, lifted by 1 and 4, cross at $(53 - 17) / 6 = 6$.](figure:envelope)

Two of them, feet $p < q$, cross exactly once, at

$$
s = \frac{(q^2 + h_q) - (p^2 + h_p)}{2\,(q - p)}
$$

To the left of $s$ the first is lower, to the right the second. So each holds one stretch at most, in the order of the feet.

**One sweep** in that order finds them. A stack holds the envelope so far, and where each parabola takes over (the first at $-\infty$).

1. Find where the new one crosses the last on the stack.
2. If the last took over there or later, it is hidden: drop it, back to 1.
3. Add the new one: it takes over at the crossing.

**Cost.** Each parabola enters once and leaves at most once: $O(n)$ for $n$ sorted feet.""",
    "vi": r"""**Đường bao dưới (lower envelope)** của nhiều đường cong là độ cao của đường thấp nhất tại mỗi $x$. Ở đây các đường cong là những parabol cùng hình dạng, $(x - p)^2 + h$ (đáy ở $p$, nâng cao thêm $h$).

![Xanh lá: đường bao dưới. Parabol đỏ không thấp nhất ở đâu cả. Hai parabol có đáy ở 4 và 7, nâng cao thêm 1 và 4, cắt nhau tại $(53 - 17) / 6 = 6$.](figure:envelope)

Hai parabol có đáy ở $p < q$ cắt nhau tại đúng một điểm:

$$
s = \frac{(q^2 + h_q) - (p^2 + h_p)}{2\,(q - p)}
$$

Bên trái $s$, parabol thứ nhất thấp hơn; bên phải $s$, parabol thứ hai thấp hơn. Vì vậy mỗi parabol chiếm nhiều nhất một đoạn, và các đoạn xếp theo thứ tự của các đáy.

**Chỉ cần quét một lượt** theo thứ tự đó là tìm được mọi đoạn. Một ngăn xếp (stack) giữ đường bao đã có, kèm chỗ bắt đầu đoạn của mỗi parabol (parabol đầu tiên: từ $-\infty$).

1. Tìm chỗ parabol mới cắt parabol trên cùng của ngăn xếp.
2. Nếu parabol trên cùng bắt đầu đoạn của nó đúng ở chỗ đó hoặc muộn hơn, nó bị che hẳn: bỏ nó, rồi quay lại bước 1.
3. Thêm parabol mới; đoạn của nó bắt đầu từ chỗ cắt.

**Chi phí.** Mỗi parabol vào ngăn xếp một lần và ra nhiều nhất một lần: $O(n)$ với $n$ đáy đã sắp xếp.""",
}

PARABOLAS = [(0, 1), (3, 5), (4, 1), (7, 4)]  # (foot, lift); the second is hidden


def crossing(one, two):
    (p, a), (q, b) = one, two
    return ((q * q + b) - (p * p + a)) / (2 * (q - p))


def figures(p, lang):
    """Four parabolas over their feet, the envelope along the lowest, and where it changes from one to the next."""
    left, right, top = -1.6, 9.2, 8.4
    wide, high, base = 31, 21, 190
    f = canvas(352, 226)
    at = lambda x, y: (8 + (x - left) * wide, base - y * high)

    def curve(foot, lift, a, b, color, width):
        reach = (top - lift) ** 0.5
        a, b = max(a, foot - reach), min(b, foot + reach)
        xs = [a + (b - a) * k / 48 for k in range(49)]
        for u, v in zip(xs, xs[1:]):
            f.segment(at(u, (u - foot) ** 2 + lift), at(v, (v - foot) ** 2 + lift), color, width=width)

    f.segment(at(left, 0), at(right, 0), "gray", width=1.2)
    hidden = PARABOLAS[1]
    lowest = [q for q in PARABOLAS if q != hidden]
    ends = [left, *(crossing(u, v) for u, v in zip(lowest, lowest[1:])), right]
    for foot, lift in PARABOLAS:
        color = "red" if (foot, lift) == hidden else "gray"
        curve(foot, lift, left, right, color, 1.4)
        f.segment(at(foot, 0), at(foot, lift), color, width=1.1, dashed=True)
        f.label(at(foot, 0), str(foot), color, offset=(0, 14))
    for (foot, lift), a, b in zip(lowest, ends, ends[1:]):
        curve(foot, lift, a, b, "green", 3.2)
    for s in ends[1:-1]:
        y = min((s - foot) ** 2 + lift for foot, lift in lowest)
        f.point(at(s, y), color="green", r=4)
        f.segment(at(s, 0), at(s, y), "green", width=1.1, dashed=True)
        f.label(at(s, 0), f"{s:g}", "green", offset=(0, 14))
    return {"envelope": f}

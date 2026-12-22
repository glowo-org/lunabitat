"""gift-wrapping: the convex hull found one vertex after another."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Gift wrapping", "vi": "Thuật toán bọc quà (gift wrapping)"}
ALSO = ["Jarvis march"]

TEXT = {
    "en": r"""**Gift wrapping** (or the Jarvis march) finds the convex hull of a set of points, the outline of a rubber band stretched around them. It goes around the hull from one corner to the next.

1. Start at the leftmost point, or the lowest one if several are leftmost. It is always a corner.
2. Guess any other point as the next corner, then check the rest. A point [to the right of the line](concept:turn-direction) from the current corner to the guess becomes the new guess. If it is on the line, keep the farther one.
3. Move to the last guess and repeat, until you are back at the start.

![The walk started at the purple point. From the current corner (orange), the next edge has all the points on its left.](figure:next_edge)

**Cost.** Each corner checks all the points: $O(NK)$ for $N$ points and $K$ corners. This is fast when the hull has few corners, and slow when it has many.""",
    "vi": r"""**Thuật toán bọc quà (gift wrapping)**, còn gọi là Jarvis march, tìm bao lồi (convex hull) của một tập điểm, tức là đường viền của sợi dây thun căng quanh chúng. Nó đi vòng quanh bao lồi, từ đỉnh này sang đỉnh kế tiếp.

1. Bắt đầu từ điểm ngoài cùng bên trái; nếu có nhiều điểm như vậy, lấy điểm thấp nhất. Điểm này luôn là một đỉnh.
2. Đoán một điểm bất kỳ khác là đỉnh kế tiếp, rồi kiểm tra các điểm còn lại. Điểm nào nằm [bên phải đường thẳng](concept:turn-direction) đi từ đỉnh hiện tại đến điểm đang đoán thì trở thành điểm đoán mới. Nếu nó nằm ngay trên đường thẳng đó, giữ điểm xa hơn.
3. Chuyển sang điểm đoán cuối cùng và lặp lại, cho đến khi về điểm bắt đầu.

![Đường đi bắt đầu ở điểm tím. Từ đỉnh hiện tại (cam), cạnh kế tiếp có mọi điểm nằm bên trái nó.](figure:next_edge)

**Chi phí.** Mỗi đỉnh phải kiểm tra mọi điểm: $O(NK)$ với $N$ điểm và $K$ đỉnh. Cách này nhanh khi bao lồi có ít đỉnh, và chậm khi có nhiều đỉnh.""",
}

START, CURRENT, NEXT = (0, 2.4), (1.8, 0), (6, 0.7)
OTHERS = [(7.4, 3), (5, 4.6), (1.6, 4.2), (2.4, 2.6), (3.9, 2), (5.6, 2.4), (3.6, 3.6)]


def figures(p, lang):
    """The hull so far, a line of sight to every point, and the edge that is chosen."""
    f = Plane(x=(-0.3, 7.7), y=(-0.3, 4.9), scale=40, pad=8)
    for q in OTHERS:
        f.segment(CURRENT, q, "light", width=1.2, dashed=True)
        f.point(q, color="gray", r=3.6)
    f.arrow(START, CURRENT, "green", width=2.4)
    f.arrow(CURRENT, NEXT, "orange", width=2.6)
    f.point(START, color="purple", r=5)
    f.point(CURRENT, color="orange", r=5)
    f.point(NEXT, color="green", r=4.5)
    return {"next_edge": f}

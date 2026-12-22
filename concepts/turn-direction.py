"""turn-direction: left, right or straight on, by the sign of the 2D cross product, y up or down."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Turn direction", "vi": "Hướng rẽ"}
ALSO = ["clockwise", "counter-clockwise", "orientation", "2D cross product", "left turn", "side of a line"]

TEXT = {
    "en": r"""The **turn direction** of three points says what you do at $b$ when you walk from $a$ to $b$ and on to $c$: turn left (counter-clockwise), turn right (clockwise), or go straight on. It is the sign of the **2D cross product** of the two steps:

$$
d = (b_x - a_x)(c_y - b_y) - (b_y - a_y)(c_x - b_x)
$$

![Blue: the step from $a$ to $b$. Orange: three ways to go on.](figure:turns)

- **$y$ up** (textbooks): $d > 0$ is a left turn, $d < 0$ a right turn.
- **$y$ down** (images): $d < 0$ is a left turn, $d > 0$ a right turn.
- $d = 0$: the three points are on one line.

Left and right are as you see them. The left turn in the picture, with $y$ down, has the steps $(3, 1)$ and $(2, -2)$, so $d = 3 \cdot (-2) - 1 \cdot 2 = -8$.

The sign also tells on which side of the line $ab$ the point $c$ is, looking from $a$ to $b$. Going counter-clockwise round a convex polygon, every turn is a left turn.""",
    "vi": r"""**Hướng rẽ** của ba điểm cho biết bạn làm gì tại $b$ khi đi từ $a$ đến $b$ rồi đi tiếp đến $c$: rẽ trái (ngược chiều kim đồng hồ), rẽ phải (cùng chiều kim đồng hồ), hay đi thẳng. Nó là dấu của **tích có hướng 2D (cross product)** của hai bước đi:

$$
d = (b_x - a_x)(c_y - b_y) - (b_y - a_y)(c_x - b_x)
$$

![Xanh dương: bước từ $a$ đến $b$. Cam: ba cách đi tiếp.](figure:turns)

- **$y$ hướng lên** (sách giáo khoa): $d > 0$ là rẽ trái, $d < 0$ là rẽ phải.
- **$y$ hướng xuống** (ảnh): $d < 0$ là rẽ trái, $d > 0$ là rẽ phải.
- $d = 0$: ba điểm nằm trên một đường thẳng.

Trái và phải là theo mắt bạn nhìn. Trong hình, với $y$ hướng xuống, lượt rẽ trái gồm hai bước $(3, 1)$ và $(2, -2)$, nên $d = 3 \cdot (-2) - 1 \cdot 2 = -8$.

Dấu của $d$ cũng cho biết điểm $c$ nằm bên nào của đường thẳng $ab$, khi nhìn từ $a$ về phía $b$. Đi ngược chiều kim đồng hồ quanh một đa giác lồi thì lần rẽ nào cũng là rẽ trái.""",
}

WORDS = {
    "en": {"left": "left turn", "on": "straight on", "right": "right turn"},
    "vi": {"left": "rẽ trái", "on": "đi thẳng", "right": "rẽ phải"},
}


def figures(p, lang):
    """One step from a to b and three second steps, on a screen."""
    words = WORDS[lang]
    a, b = (0, 1), (3, 2)
    f = Plane(x=(-0.5, 8.6), y=(-0.5, 4.6), y_down=True, scale=36, pad=6)
    f.grid()
    f.arrow(a, b, "blue", width=2.6)
    for c, name in (((5, 0), "left"), ((6, 3), "on"), ((4, 4), "right")):
        f.arrow(b, c, "orange", width=2.6)
        f.point(c, r=3.2)
        f.label(c, "c", offset=(12, 0))
        f.note(c, words[name], "ink", offset=(22, 1), anchor="start")
    for q in (a, b):
        f.point(q, r=3.2)
    f.label(a, "a", offset=(0, -14))
    f.label(b, "b", offset=(-4, 16))
    return {"turns": f}

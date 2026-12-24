"""cross-product: a third vector at a right angle to two others, as long as their parallelogram is large, on the right-hand side."""
from math import hypot

from draw import Space

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Cross product", "vi": "Tích có hướng (cross product)"}
ALSO = ["3D cross product", "vector product", "right-hand rule", "np.cross"]

TEXT = {
    "en": r"""The **cross product** $a \times b$ of two vectors in space is a third vector, perpendicular to both.

$$
a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix}
$$

$$
\begin{bmatrix} 3 \\ 0 \\ 1 \end{bmatrix} \times \begin{bmatrix} 0 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \cdot 1 - 1 \cdot 2 \\ 1 \cdot 0 - 3 \cdot 1 \\ 3 \cdot 2 - 0 \cdot 0 \end{bmatrix} = \begin{bmatrix} -2 \\ -3 \\ 6 \end{bmatrix}
$$

![The example: $a$, $b$ and their parallelogram, and $a \times b$ at a right angle to it.](figure:product)

- **Length**: $\lVert a \times b \rVert$ is the area of the parallelogram of $a$ and $b$, here $\sqrt{4 + 9 + 36} = 7$. It is 0 when both lie on one line.
- **Side**: the **right-hand rule**. Curl the fingers of your right hand from $a$ to $b$: the thumb points along $a \times b$.
- **Order**: swap the two and it turns round, $b \times a = -(a \times b)$.

For two vectors of the plane (third entry 0) only the last entry is left, $a_1 b_2 - a_2 b_1$: the signed area of their parallelogram. Its sign is a [turn direction](concept:turn-direction).

**The trap.** The middle entry starts with $a_3 b_1$, not with $a_1 b_3$. Check with two [dot products](concept:dot-product): $a \cdot (a \times b)$ and $b \cdot (a \times b)$ must be 0.""",
    "vi": r"""**Tích có hướng (cross product)** $a \times b$ của hai vectơ trong không gian là một vectơ thứ ba, vuông góc với cả hai.

$$
a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix}
$$

$$
\begin{bmatrix} 3 \\ 0 \\ 1 \end{bmatrix} \times \begin{bmatrix} 0 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \cdot 1 - 1 \cdot 2 \\ 1 \cdot 0 - 3 \cdot 1 \\ 3 \cdot 2 - 0 \cdot 0 \end{bmatrix} = \begin{bmatrix} -2 \\ -3 \\ 6 \end{bmatrix}
$$

![Ví dụ trên: $a$, $b$ với hình bình hành của chúng, và $a \times b$ vuông góc với hình đó.](figure:product)

- **Độ dài**: $\lVert a \times b \rVert$ là diện tích hình bình hành dựng trên $a$ và $b$, ở đây là $\sqrt{4 + 9 + 36} = 7$. Nó bằng 0 khi hai vectơ nằm trên cùng một đường thẳng.
- **Phía**: theo **quy tắc bàn tay phải (right-hand rule)**. Khum các ngón của bàn tay phải theo chiều từ $a$ sang $b$, ngón cái sẽ chỉ hướng của $a \times b$.
- **Thứ tự**: đổi chỗ hai vectơ thì kết quả quay ngược lại, $b \times a = -(a \times b)$.

Với hai vectơ của mặt phẳng (phần tử thứ ba bằng 0), chỉ còn lại phần tử cuối, $a_1 b_2 - a_2 b_1$: diện tích có dấu của hình bình hành. Dấu của nó cho biết [hướng rẽ](concept:turn-direction).

**Chỗ dễ sai.** Phần tử ở giữa bắt đầu bằng $a_3 b_1$, không phải $a_1 b_3$. Hãy kiểm tra bằng hai [tích vô hướng (dot product)](concept:dot-product): $a \cdot (a \times b)$ và $b \cdot (a \times b)$ đều phải bằng 0.""",
}


# seen from above the parallelogram, so that the turn from a to b is counter-clockwise on the page too: from
# below it the picture would show a left-hand rule
TURN, TILT = 35, 10


def figures(p, lang):
    """The example's two arrows, the parallelogram they span, a x b standing on it, and b x a dashed."""
    o, a, b, far = (0, 0, 0), (3, 0, 1), (0, 2, 1), (3, 2, 2)
    c, back = (-2, -3, 6), (2, 3, -6)
    f = Space(turn=TURN, tilt=TILT, scale=26, pad=24, fit=[o, a, b, far, c, back])
    f.polygon([o, a, far, b], "purple", opacity=0.18)
    f.vector(back, "gray", width=1.6, dashed=True)
    f.vector(a, "blue", width=2.6).vector(b, "orange", width=2.6).vector(c, "green", width=2.8)
    for v in (a, b):  # the two right angles, drawn in space
        s, t = [0.6 * q / hypot(*v) for q in v], [0.6 * q / hypot(*c) for q in c]
        f.segment(s, [m + n for m, n in zip(s, t)], "gray", width=1.3)
        f.segment(t, [m + n for m, n in zip(s, t)], "gray", width=1.3)
    f.label(a, "a", "blue", offset=(13, 2))
    f.label(b, "b", "orange", offset=(-12, -4))
    f.label(c, r"a \times b", "green", offset=(12, 6), anchor="start")
    f.label(back, r"b \times a", "gray", offset=(12, -6), anchor="start")
    return {"product": f}

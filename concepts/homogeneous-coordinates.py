"""homogeneous-coordinates: a point with one more number, equal up to a multiple, read by dividing by the last."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Homogeneous coordinates", "vi": "Toạ độ thuần nhất (homogeneous coordinates)"}
ALSO = ["projective coordinates", "projective division", "perspective division"]

TEXT = {
    "en": r"""**Homogeneous coordinates** write a point $(x, y)$ of the plane with one more number, as $(x, y, 1)$. Every multiple $(wx, wy, w)$ with $w \ne 0$ stands for the same point. To read a point, divide by the last number: $(6, 4, 2)$ is $(3, 2, 1)$, the point $(3, 2)$.

![Seen from the side ($y$ is not drawn): all multiples lie on one line through 0, and dividing by $w$ goes to $w = 1$.](figure:one_line)

**Why.** A shift becomes a [matrix product](concept:matrix-vector-product), as [rotation and scaling](concept:plane-transformations) already are. Here $(3, 2)$ is shifted by $(5, -1)$:

$$
\begin{bmatrix} 1 & 0 & 5 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 8 \\ 1 \\ 1 \end{bmatrix}
$$

And a matrix cannot divide, but it can put the number to divide by last, such as the depth of a point seen by a camera.

In space, a point is $(x, y, z, 1)$, and a [rigid transform](concept:rigid-transform) is one 4×4 matrix.

**The trap.** $(6, 4, 2)$ is not the point $(6, 4)$: divide first. After dividing, the 2 is gone: keep it if you need it later. If the last number is 0, there is no point to read: $(3, 2, 0)$ is a direction.""",
    "vi": r"""**Toạ độ thuần nhất** viết một điểm $(x, y)$ của mặt phẳng với thêm một số nữa, thành $(x, y, 1)$. Mọi bội $(wx, wy, w)$ với $w \ne 0$ đều chỉ cùng một điểm đó. Muốn đọc ra điểm, chia cho số cuối: $(6, 4, 2)$ là $(3, 2, 1)$, tức điểm $(3, 2)$.

![Nhìn từ bên cạnh (không vẽ $y$): mọi bội nằm trên một đường thẳng qua 0, và chia cho $w$ là đi tới $w = 1$.](figure:one_line)

**Để làm gì.** Phép tịnh tiến trở thành một [phép nhân ma trận](concept:matrix-vector-product), như [phép quay và phép co giãn](concept:plane-transformations) vốn đã thế. Ở đây $(3, 2)$ được tịnh tiến theo $(5, -1)$:

$$
\begin{bmatrix} 1 & 0 & 5 \\ 0 & 1 & -1 \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} 3 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 8 \\ 1 \\ 1 \end{bmatrix}
$$

Ngoài ra, ma trận không chia được, nhưng nó có thể đặt số chia vào vị trí cuối, chẳng hạn độ sâu của một điểm mà máy ảnh nhìn thấy.

Trong không gian, một điểm là $(x, y, z, 1)$, và một [phép biến đổi cứng](concept:rigid-transform) là một ma trận 4×4.

**Chỗ dễ sai.** $(6, 4, 2)$ không phải là điểm $(6, 4)$: phải chia trước đã. Chia xong thì số 2 mất đi: hãy giữ nó lại nếu sau này còn cần. Nếu số cuối là 0 thì không có điểm nào để đọc: $(3, 2, 0)$ là một hướng.""",
}

WORDS = {
    "en": {"direction": "a direction"},
    "vi": {"direction": "một hướng"},
}

X, Y, W = 3, 2, 2  # the point (3, 2), and the multiple of it that is drawn


def figures(p, lang):
    """The (x, w) plane: the multiples of (3, 2, 1) on a line through 0, the level w = 1, and (3, 2, 0) along the axis."""
    words, left, base, step, rise = WORDS[lang], 34, 148, 40, 50
    f = canvas(344, 180)
    at = lambda x, w: (left + x * step, base - w * rise)
    f.arrow(at(0, 0), at(7.3, 0), "gray", width=1.2)
    f.arrow(at(0, 0), at(0, 2.7), "gray", width=1.2)
    f.label(at(7.3, 0), "x", "gray", offset=(4, 14))
    f.label(at(0, 2.7), "w", "gray", offset=(-13, 4))
    f.segment(at(0, 1), at(7.2, 1), "green", width=1.6)
    f.label(at(0, 1), "1", "green", offset=(-12, 0))
    f.label(at(7.2, 1), "w = 1", "green", offset=(-2, 14), anchor="end")
    f.segment(at(0, 0), at(X * 2.45, 2.45), "blue", width=1.6)
    f.point(at(X * W, W), color="blue", r=4.4)
    f.label(at(X * W, W), f"({X * W}, {Y * W}, {W})", "blue", offset=(-8, -13), anchor="end")
    f.point(at(X, 1), color="green", r=4.4)
    f.label(at(X, 1), f"({X}, {Y}, 1)", "green", offset=(-6, -14), anchor="end")
    f.arrow(at(0, 0), at(X, 0), "orange", width=2.4)
    f.label(at(X, 0), f"({X}, {Y}, 0)", "orange", offset=(0, 17))
    f.note(at(X, 0), words["direction"], "orange", offset=(38, 17), anchor="start")
    f.point(at(0, 0), color="ink", r=3.4)
    f.label(at(0, 0), "0", offset=(-12, 6))
    return {"one_line": f}

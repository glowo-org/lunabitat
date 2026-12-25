"""orthogonal-matrix: columns of length 1 at right angles, the test with the transpose, and what such a matrix keeps."""
from draw import Plane, row

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Orthogonal matrix", "vi": "Ma trận trực giao (orthogonal matrix)"}
ALSO = ["orthonormal", "orthonormal columns", "orthonormal basis", "orthonormal vectors"]

TEXT = {
    "en": r"""An **orthogonal matrix** $Q$ is a square matrix whose columns are **orthonormal**: each has length 1, and any two stand at a right angle. The test is one product:

$$
Q^\top Q = I
$$

$$
\begin{bmatrix} 0.8 & 0.6 \\ -0.6 & 0.8 \end{bmatrix} \begin{bmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

The entries of the product are the [dot products](concept:dot-product) of the columns: 1 on the diagonal for the lengths, 0 elsewhere for the right angles.

- **The way back is free**: the [inverse](concept:matrix-inverse) is the [transpose](concept:matrix-transpose), $Q^{-1} = Q^\top$. So coordinates in the basis of the columns are dot products, $c = Q^\top x$.
- **Lengths and angles stay**: $\lVert Qx \rVert = \lVert x \rVert$ and $(Qx) \cdot (Qy) = x \cdot y$.
- **Two kinds**: a rotation has the determinant $+1$, a mirror image $-1$. The test does not tell them apart.

![Both pass the test. Left, the F is turned; right, it is mirrored.](figure:kinds)

**The trap.** Right angles alone are not enough: the lengths must be 1. And a matrix with more rows than columns can pass $Q^\top Q = I$, but it is not square and has no inverse.""",
    "vi": r"""**Ma trận trực giao (orthogonal matrix)** $Q$ là ma trận vuông có các cột **trực chuẩn (orthonormal)**: cột nào cũng dài 1, và hai cột bất kỳ vuông góc với nhau. Chỉ cần một phép nhân để kiểm tra:

$$
Q^\top Q = I
$$

$$
\begin{bmatrix} 0.8 & 0.6 \\ -0.6 & 0.8 \end{bmatrix} \begin{bmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}
$$

Các phần tử của tích này là [tích vô hướng](concept:dot-product) của các cột với nhau: số 1 trên đường chéo là nhờ độ dài, số 0 ở những chỗ khác là nhờ góc vuông.

- **Đường về có sẵn**: [nghịch đảo](concept:matrix-inverse) chính là [chuyển vị (transpose)](concept:matrix-transpose), $Q^{-1} = Q^\top$. Vì vậy toạ độ trong cơ sở gồm các cột là những tích vô hướng, $c = Q^\top x$.
- **Độ dài và góc giữ nguyên**: $\lVert Qx \rVert = \lVert x \rVert$ và $(Qx) \cdot (Qy) = x \cdot y$.
- **Có hai loại**: phép quay có định thức $+1$, phép lật gương có định thức $-1$. Phép kiểm tra trên không phân biệt được hai loại này.

![Cả hai đều qua được phép kiểm tra. Trái: chữ F bị quay; phải: chữ F bị lật.](figure:kinds)

**Chỗ dễ sai.** Chỉ có góc vuông thì chưa đủ: các cột còn phải dài 1. Và một ma trận có nhiều hàng hơn cột vẫn có thể thoả $Q^\top Q = I$, nhưng nó không vuông và không có nghịch đảo.""",
}

F = [(0, 0), (0.4, 0), (0.4, 0.8), (1, 0.8), (1, 1.2), (0.4, 1.2), (0.4, 1.6), (1.3, 1.6), (1.3, 2), (0, 2)]


def figures(p, lang):
    """The columns of a rotation and of a mirror on the unit circle, each with the F it makes."""
    q1, panels = (0.8, 0.6), []
    for q2, sign in (((-0.6, 0.8), "1"), ((0.6, -0.8), "-1")):
        f = Plane(x=(-1.2, 1.2), y=(-1.2, 1.2), scale=62, pad=2)
        f.turn_arrow((0, 0), 1, 0, 360, "light", width=1.4, head=False)
        shape = [(0.24 + 0.27 * a, 0.2 + 0.27 * b) for a, b in F]
        f.polygon([(q1[0] * a + q2[0] * b, q1[1] * a + q2[1] * b) for a, b in shape], "purple", opacity=0.22, width=1.3)
        f.right_angle((0, 0), q1, q2, size=8)
        f.arrow((0, 0), q1, "blue", width=2.6)
        f.arrow((0, 0), q2, "orange", width=2.6)
        f.label(q1, "q_1", "blue", offset=(11, -8))
        f.label(q2, "q_2", "orange", offset=(-9, -11) if q2[1] > 0 else (11, 9))
        panels.append((f, rf"det $Q = {sign}$"))
    return {"kinds": row(*[f for f, _ in panels], captions=[c for _, c in panels], gap=22)}

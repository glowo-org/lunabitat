"""symmetric-eigen: a symmetric matrix as stretches along eigenvectors at right angles, Q Lambda Q^T or a sum of layers."""
from draw import Plane, row

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Eigenvectors of a symmetric matrix", "vi": "Vectơ riêng của ma trận đối xứng (symmetric matrix)"}
ALSO = ["symmetric matrix", "spectral theorem", "spectral decomposition", "eigendecomposition", "orthogonal diagonalization",
        "orthogonal eigenvectors", "np.linalg.eigh"]

TEXT = {
    "en": r"""A **symmetric matrix** $M$, equal to its own [transpose](concept:matrix-transpose), always has real [eigenvalues](concept:eigenvalues-and-eigenvectors), and eigenvectors at right angles to each other.

![Two matrices, and their eigenvectors with length 1. Left: the $M$ of the example.](figure:angles)

Put the eigenvectors, with length 1, in the columns of $Q$, an [orthogonal matrix](concept:orthogonal-matrices), and the eigenvalues, in the same order, on the diagonal of $\Lambda$:

$$
M = Q \Lambda Q^\top = \lambda_1 q_1 q_1^\top + \lambda_2 q_2 q_2^\top
$$

A $3 \times 3$ matrix has a third term. Here $q q^\top$, a column times a row, is a matrix: $\begin{bmatrix} x^2 & xy \\ xy & y^2 \end{bmatrix}$ for $q = (x, y)$.

**Example.** $M = \begin{bmatrix} 7 & 2 \\ 2 & 4 \end{bmatrix}$ has $\lambda^2 - 11\lambda + 24 = 0$, so $\lambda_1 = 8$ and $\lambda_2 = 3$. For 8, $(M - 8I)v = 0$ gives $(2, 1)$. For 3, take the right angle: $(-1, 2)$. Divide by the length: $q_1 = (2, 1) / \sqrt5$, $q_2 = (-1, 2) / \sqrt5$.

$$
M = 8 \cdot \frac15 \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + 3 \cdot \frac15 \begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}
$$

If two eigenvalues are equal, choose their eigenvectors at right angles.

**The trap.** Without length 1, the products are wrong: $(2, 1)$ itself makes the first one 5 times too large. And a matrix that is not symmetric promises none of this.""",
    "vi": r"""**Ma trận đối xứng (symmetric matrix)** $M$, tức ma trận bằng [chuyển vị (transpose)](concept:matrix-transpose) của chính nó, luôn có các [trị riêng (eigenvalue)](concept:eigenvalues-and-eigenvectors) là số thực, và các vectơ riêng vuông góc với nhau.

![Hai ma trận, và các vectơ riêng có độ dài 1 của chúng. Trái: ma trận $M$ trong ví dụ.](figure:angles)

Đặt các vectơ riêng, với độ dài 1, vào các cột của $Q$, một [ma trận trực giao (orthogonal matrix)](concept:orthogonal-matrices), và đặt các trị riêng, theo cùng thứ tự, lên đường chéo của $\Lambda$:

$$
M = Q \Lambda Q^\top = \lambda_1 q_1 q_1^\top + \lambda_2 q_2 q_2^\top
$$

Ma trận $3 \times 3$ có thêm số hạng thứ ba. Ở đây $q q^\top$, một cột nhân một hàng, là một ma trận: $\begin{bmatrix} x^2 & xy \\ xy & y^2 \end{bmatrix}$ với $q = (x, y)$.

**Ví dụ.** $M = \begin{bmatrix} 7 & 2 \\ 2 & 4 \end{bmatrix}$ có $\lambda^2 - 11\lambda + 24 = 0$, nên $\lambda_1 = 8$ và $\lambda_2 = 3$. Với 8, $(M - 8I)v = 0$ cho $(2, 1)$. Với 3, lấy hướng vuông góc: $(-1, 2)$. Chia cho độ dài: $q_1 = (2, 1) / \sqrt5$, $q_2 = (-1, 2) / \sqrt5$.

$$
M = 8 \cdot \frac15 \begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix} + 3 \cdot \frac15 \begin{bmatrix} 1 & -2 \\ -2 & 4 \end{bmatrix}
$$

Nếu hai trị riêng bằng nhau, hãy chọn hai vectơ riêng vuông góc với nhau.

**Chỗ dễ sai.** Nếu độ dài không phải là 1 thì các tích sẽ sai: dùng thẳng $(2, 1)$ làm tích đầu lớn gấp 5 lần. Còn ma trận không đối xứng thì không bảo đảm điều nào ở trên.""",
}

WORDS = {
    "en": ("symmetric", "not symmetric"),
    "vi": ("đối xứng", "không đối xứng"),
}


def figures(p, lang):
    """The eigenvectors, of length 1, of [[7, 2], [2, 4]] and of [[3, -2], [2, -2]], which is not symmetric."""
    n, panels = 5 ** 0.5, []
    for first, second in (((2, 1), (-1, 2)), ((2, 1), (1, 2))):
        f = Plane(x=(-1.25, 1.25), y=(-1.05, 1.25), scale=62, pad=2)
        a, b = (tuple(c / n for c in v) for v in (first, second))
        f.line((0, 0), a, "light", width=1.4)
        f.line((0, 0), b, "light", width=1.4)
        f.angle((0, 0), a, b, "gray", radius=20)
        f.arrow((0, 0), a, "blue", width=2.6)
        f.arrow((0, 0), b, "orange", width=2.6)
        f.label(a, "q_1" if not panels else "v_1", "blue", offset=(6, 14))
        f.label(b, "q_2" if not panels else "v_2", "orange", offset=(-16, -2))
        panels.append(f)
    return {"angles": row(*panels, captions=WORDS[lang], gap=24)}

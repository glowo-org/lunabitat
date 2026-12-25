"""gram-schmidt: orthonormal vectors out of independent ones, one after the other, and the factorisation A = QR it leaves."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Gram–Schmidt", "vi": "Gram–Schmidt"}
ALSO = ["Gram-Schmidt process", "orthogonalisation", "orthogonalization", "orthonormalization", "QR factorisation",
        "QR factorization", "QR decomposition", "np.linalg.qr"]

TEXT = {
    "en": r"""**Gram–Schmidt** turns [independent](concept:basis-and-dimension) vectors $a_1, a_2, \dots$ into [orthonormal](concept:orthogonal-matrices) ones, $q_1, q_2, \dots$, one after the other. For each $a_k$:

1. Take away its [part along](concept:vector-projection) every $q$ you already have. As $q$ has length 1, nothing is divided.
2. Scale the rest, $u_k$, to length 1.

$$
u_k = a_k - (q_1 \cdot a_k)\,q_1 - (q_2 \cdot a_k)\,q_2 - \dots
$$

$$
q_k = \frac{u_k}{\lVert u_k \rVert}
$$

So $q_1$ keeps the direction of $a_1$. If a rest is 0, the vectors were not independent.

![$a_1 = (4, 3)$ and $a_2 = (0, 5)$. Purple: the part of $a_2$ along $q_1$. Green: the rest.](figure:moves)

**The numbers on the way** give the **QR factorisation** $A = QR$, with the $a$'s and the $q$'s as columns:

$$
\begin{bmatrix} 4 & 0 \\ 3 & 5 \end{bmatrix} = \begin{bmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{bmatrix} \begin{bmatrix} 5 & 3 \\ 0 & 4 \end{bmatrix}
$$

$R$ is upper triangular: $\lVert u_k \rVert$ on the diagonal, $q_j \cdot a_k$ above it.

**The trap.** Take away the parts along the $q$'s, not along the $a$'s, which overlap. And `np.linalg.qr` may give a $q$ with the opposite sign.""",
    "vi": r"""**Gram–Schmidt** biến các vectơ [độc lập (independent)](concept:basis-and-dimension) $a_1, a_2, \dots$ thành các vectơ [trực chuẩn (orthonormal)](concept:orthogonal-matrices) $q_1, q_2, \dots$, lần lượt từng vectơ một. Với mỗi $a_k$:

1. Bỏ đi [hình chiếu (projection)](concept:vector-projection) của nó lên từng $q$ đã có. Vì $q$ dài 1 nên không phải chia gì cả.
2. Co giãn phần còn lại, $u_k$, về độ dài 1.

$$
u_k = a_k - (q_1 \cdot a_k)\,q_1 - (q_2 \cdot a_k)\,q_2 - \dots
$$

$$
q_k = \frac{u_k}{\lVert u_k \rVert}
$$

Vì vậy $q_1$ giữ nguyên hướng của $a_1$. Nếu có phần còn lại nào bằng 0 thì các vectơ ban đầu không độc lập.

![$a_1 = (4, 3)$ và $a_2 = (0, 5)$. Tím: hình chiếu của $a_2$ lên $q_1$. Xanh lá: phần còn lại.](figure:moves)

**Các con số gặp trên đường đi** cho ra **phân tích QR (QR factorisation)** $A = QR$, với các $a$ và các $q$ làm cột:

$$
\begin{bmatrix} 4 & 0 \\ 3 & 5 \end{bmatrix} = \begin{bmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{bmatrix} \begin{bmatrix} 5 & 3 \\ 0 & 4 \end{bmatrix}
$$

$R$ là ma trận tam giác trên (upper triangular): $\lVert u_k \rVert$ nằm trên đường chéo, $q_j \cdot a_k$ nằm phía trên đường chéo.

**Chỗ dễ sai.** Hãy bỏ hình chiếu lên các $q$, không phải lên các $a$: hình chiếu lên các $a$ chồng lấn nhau. Và `np.linalg.qr` có thể trả về một $q$ ngược dấu.""",
}


def figures(p, lang):
    """The example: a2 split into its part along q1 and the rest u2, with q1 and q2 on top."""
    o, a1, a2, q1, q2 = (0, 0), (4, 3), (0, 5), (0.8, 0.6), (-0.6, 0.8)
    part, rest = (2.4, 1.8), (-2.4, 3.2)
    f = Plane(x=(-3.2, 4.8), y=(-0.5, 5.5), scale=40, pad=4)
    f.grid()
    f.segment(o, part, "purple", width=8)
    f.arrow(o, a1, "blue", width=2.4)
    f.arrow(o, a2, "orange", width=2.4)
    f.segment(a2, part, "gray", width=1.4, dashed=True)
    f.right_angle(part, o, a2)
    f.arrow(o, rest, "green", width=2.4)
    f.arrow(o, q1, "ink", width=3)
    f.arrow(o, q2, "ink", width=3)
    f.label(a1, "a_1", "blue", offset=(13, -6))
    f.label(a2, "a_2", "orange", offset=(15, 0))
    f.label(rest, "u_2", "green", offset=(-13, -8))
    f.label(q1, "q_1", offset=(4, 17))
    f.label(q2, "q_2", offset=(-17, 2))
    f.label(part, r"3\,q_1", "purple", offset=(10, 18))
    return {"moves": f}

"""eigenpairs: the vectors a matrix only stretches, their factors, and how to find both for two rows and two columns."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Eigenvalues and eigenvectors", "vi": "Trị riêng và vectơ riêng (eigenvalue, eigenvector)"}
ALSO = ["eigenvalue", "eigenvector", "eigenpair", "characteristic polynomial", "characteristic equation", "np.linalg.eig"]

TEXT = {
    "en": r"""An **eigenvector** of a square matrix $A$ is a vector $v$, not 0, that $A$ only stretches or shrinks. The factor is its **eigenvalue** $\lambda$:

$$
Av = \lambda v
$$

![Solid: before $A$; dashed: after. $v_1$ is doubled, $v_2$ is turned round. $w$ leaves its line: no eigenvector.](figure:stay)

A negative $\lambda$ turns $v$ round, on the same line. Any nonzero multiple of $v$ is an eigenvector too, with the same $\lambda$.

**By hand**, for $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:

1. **The factors.** $Av = \lambda v$ means $(A - \lambda I)v = 0$. For a $v$ other than 0, the [determinant](concept:matrix-inverse) must be 0:

$$
\det(A - \lambda I) = \lambda^2 - (a + d)\lambda + (ad - bc) = 0
$$

The factors add up to $a + d$ and multiply to $ad - bc$.

2. **The vectors.** For each $\lambda$, solve $(A - \lambda I)v = 0$, a [null space](concept:rank-nullspace).

The picture has $A = \begin{bmatrix} 3 & -2 \\ 2 & -2 \end{bmatrix}$: $\lambda^2 - \lambda - 2 = 0$, so $\lambda = 2$ or $-1$. For $\lambda = 2$, $(A - 2I)v = 0$ is

$$
\begin{bmatrix} 1 & -2 \\ 2 & -4 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = 0
$$

Both rows say $x = 2y$ (one nonzero row is enough), so $v_1 = (2, 1)$. Likewise, $\lambda = -1$ gives $v_2 = (1, 2)$.

**The trap.** The row $(1, -2)$ is an equation, not the eigenvector. Check yours: $A v_1 = (4, 2) = 2 v_1$.""",
    "vi": r"""**Vectơ riêng (eigenvector)** của một ma trận vuông $A$ là một vectơ $v$, khác 0, mà $A$ chỉ kéo dài ra hoặc co ngắn lại. Số nhân đó là **trị riêng (eigenvalue)** $\lambda$ của nó:

$$
Av = \lambda v
$$

![Nét liền: trước khi nhân với $A$; nét đứt: sau khi nhân. $v_1$ dài gấp đôi, $v_2$ quay ngược lại. $w$ lệch khỏi đường thẳng của nó: không phải vectơ riêng.](figure:stay)

$\lambda$ âm làm $v$ quay ngược lại, nhưng vẫn trên đường thẳng cũ. Mọi bội của $v$, trừ 0, cũng là vectơ riêng, với cùng $\lambda$.

**Tính tay**, với $A = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$:

1. **Tìm trị riêng.** $Av = \lambda v$ nghĩa là $(A - \lambda I)v = 0$. Muốn có $v$ khác 0 thì [định thức (determinant)](concept:matrix-inverse) phải bằng 0:

$$
\det(A - \lambda I) = \lambda^2 - (a + d)\lambda + (ad - bc) = 0
$$

Vì vậy hai trị riêng có tổng là $a + d$ và tích là $ad - bc$.

2. **Tìm vectơ riêng.** Với mỗi $\lambda$, giải $(A - \lambda I)v = 0$, tức là tìm một [không gian null (null space)](concept:rank-nullspace).

Trong hình, $A = \begin{bmatrix} 3 & -2 \\ 2 & -2 \end{bmatrix}$: $\lambda^2 - \lambda - 2 = 0$, nên $\lambda = 2$ hoặc $-1$. Với $\lambda = 2$, $(A - 2I)v = 0$ là

$$
\begin{bmatrix} 1 & -2 \\ 2 & -4 \end{bmatrix} \begin{bmatrix} x \\ y \end{bmatrix} = 0
$$

Cả hai hàng đều cho $x = 2y$ (một hàng khác 0 là đủ), nên $v_1 = (2, 1)$. Tương tự, $\lambda = -1$ cho $v_2 = (1, 2)$.

**Chỗ dễ sai.** Hàng $(1, -2)$ là một phương trình, không phải vectơ riêng. Hãy thử lại kết quả: $A v_1 = (4, 2) = 2 v_1$.""",
}


def figures(p, lang):
    """Both eigenvectors of [[3, -2], [2, -2]] and a vector that is none, each with where the matrix sends it."""
    f = Plane(x=(-2.5, 4.9), y=(-2.6, 2.7), scale=45, pad=4)
    f.grid()
    o = (0, 0)
    f.line(o, (2, 1), "light", width=1.4)
    f.line(o, (1, 2), "light", width=1.4)
    for v, image, color, name, at, image_at in (
        ((2, 1), (4, 2), "blue", "v_1", (4, 15), (6, 17)),
        ((1, 2), (-1, -2), "orange", "v_2", (-20, -2), (-20, 0)),
        ((0, -1), (2, 2), "gray", "w", (14, 2), (16, -6)),
    ):
        f.arrow(o, image, color, width=2, dashed=True)
        f.arrow(o, v, color, width=3)
        f.label(v, name, color, offset=at)
        f.label(image, "A" + name, color, offset=image_at)
    return {"stay": f}

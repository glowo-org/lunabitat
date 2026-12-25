"""svd: any matrix as turn, stretch, turn; the ellipse of the unit circle, and the singular values by hand from A^T A."""
from draw import Plane, row

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Singular value decomposition", "vi": "Phân tích trị kỳ dị (singular value decomposition, SVD)"}
ALSO = ["SVD", "singular value", "singular vector", "U Sigma V^T", "np.linalg.svd"]

TEXT = {
    "en": r"""The **singular value decomposition** (SVD) writes any matrix $A$ as three steps: turn, stretch along the axes, turn.

$$
\underset{m \times n}{A} = \underset{m \times m}{U} \; \underset{m \times n}{\Sigma} \; \underset{n \times n}{V^\top}
$$

- $V^\top$ turns the columns $v_i$ of $V$ onto the axes.
- $\Sigma$ stretches axis $i$ by the **singular value** $\sigma_i \ge 0$, the largest first.
- $U$ turns the axes onto its columns $u_i$.

$U$ and $V$ are [orthogonal](concept:orthogonal-matrices): each turns or mirrors. So $A v_i = \sigma_i u_i$, and the unit circle becomes an ellipse:

![Left: $v_1$ and $v_2$ on the unit circle. Right: after $A$, the half-axes $\sigma_1 u_1$ and $\sigma_2 u_2$.](figure:circle)

**By hand**, for $A = \begin{bmatrix} 2 & -1 \\ 2 & 2 \end{bmatrix}$:

1. $A^\top A = \begin{bmatrix} 8 & 2 \\ 2 & 5 \end{bmatrix}$ is symmetric. Its [eigenvalues](concept:spectral-theorem) are the $\sigma_i^2$: 9 and 4 ($\lambda^2 - 13\lambda + 36 = 0$), so $\sigma_1 = 3$, $\sigma_2 = 2$. Its unit eigenvectors are the $v_i$: $v_1 = (2, 1) / \sqrt5$, $v_2 = (-1, 2) / \sqrt5$.
2. $u_i = A v_i / \sigma_i$ if $\sigma_i > 0$: $u_1 = (3, 6) / (3 \sqrt5) = (1, 2) / \sqrt5$, $u_2 = (-2, 1) / \sqrt5$. If $v_i$ changes sign, so does $u_i$.

**The trap.** Singular values are not eigenvalues: this $A$ has no real eigenvalue. And `np.linalg.svd` returns $V^\top$, with the $v_i$ as **rows**.""",
    "vi": r"""**Phân tích trị kỳ dị (singular value decomposition, SVD)** viết một ma trận $A$ bất kỳ thành ba bước: quay, kéo giãn dọc theo các trục, rồi quay.

$$
\underset{m \times n}{A} = \underset{m \times m}{U} \; \underset{m \times n}{\Sigma} \; \underset{n \times n}{V^\top}
$$

- $V^\top$ quay các cột $v_i$ của $V$ về các trục.
- $\Sigma$ kéo giãn trục $i$ theo **trị kỳ dị (singular value)** $\sigma_i \ge 0$, số lớn nhất đứng đầu.
- $U$ quay các trục đến các cột $u_i$ của nó.

$U$ và $V$ là [ma trận trực giao](concept:orthogonal-matrices): mỗi ma trận quay hoặc lật. Vì vậy $A v_i = \sigma_i u_i$, và đường tròn đơn vị trở thành một hình elip:

![Trái: $v_1$ và $v_2$ trên đường tròn đơn vị. Phải: sau khi nhân với $A$, hai bán trục $\sigma_1 u_1$ và $\sigma_2 u_2$.](figure:circle)

**Tính tay**, với $A = \begin{bmatrix} 2 & -1 \\ 2 & 2 \end{bmatrix}$:

1. $A^\top A = \begin{bmatrix} 8 & 2 \\ 2 & 5 \end{bmatrix}$ là ma trận đối xứng. Các [trị riêng](concept:spectral-theorem) của nó là các $\sigma_i^2$: 9 và 4 ($\lambda^2 - 13\lambda + 36 = 0$), nên $\sigma_1 = 3$, $\sigma_2 = 2$. Các vectơ riêng có độ dài 1 của nó là các $v_i$: $v_1 = (2, 1) / \sqrt5$, $v_2 = (-1, 2) / \sqrt5$.
2. $u_i = A v_i / \sigma_i$ nếu $\sigma_i > 0$: $u_1 = (3, 6) / (3 \sqrt5) = (1, 2) / \sqrt5$, $u_2 = (-2, 1) / \sqrt5$. Nếu $v_i$ đổi dấu thì $u_i$ cũng đổi dấu.

**Chỗ dễ sai.** Trị kỳ dị không phải là trị riêng: ma trận $A$ này không có trị riêng thực nào. Và `np.linalg.svd` trả về $V^\top$, với các $v_i$ là các **hàng**.""",
}


def figures(p, lang):
    """The unit circle with v_1 and v_2, and the ellipse that [[2, -1], [2, 2]] makes of it."""
    n = 5 ** 0.5
    v1, v2 = (2 / n, 1 / n), (-1 / n, 2 / n)
    apply = lambda v: (2 * v[0] - v[1], 2 * v[0] + 2 * v[1])
    panels = []
    for x, y, a, b, names, at in (
        (1.25, 1.35, v1, v2, ("v_1", "v_2"), ((13, -6), (-8, -13))),
        (2.8, 3.0, apply(v1), apply(v2), (r"\sigma_1u_1", r"\sigma_2u_2"), ((24, 2), (-16, -13))),
    ):
        f = Plane(x=(-x, x), y=(-y, y), scale=36, pad=8)
        f.grid()
        f.ellipse((0, 0), a, b, "purple", opacity=0.08)
        f.right_angle((0, 0), a, b, size=8)
        f.arrow((0, 0), a, "blue", width=2.6)
        f.arrow((0, 0), b, "orange", width=2.6)
        f.label(a, names[0], "blue", offset=at[0])
        f.label(b, names[1], "orange", offset=at[1])
        panels.append(f)
    return {"circle": row(*panels, between="→", gap=34)}

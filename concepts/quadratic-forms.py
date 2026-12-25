"""quadratic-forms: x^T M x as one number, without its cross term in the eigen-axes; bowl, trough or saddle, and the ellipse."""
from draw import Plane, row

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Quadratic form", "vi": "Dạng toàn phương (quadratic form)"}
ALSO = ["positive definite", "positive semidefinite", "negative definite", "indefinite", "cross term"]

TEXT = {
    "en": r"""A **quadratic form** $x^\top M x$ makes one number from a vector $x$, with a symmetric matrix $M$:

$$
x^\top \begin{bmatrix} a & b \\ b & c \end{bmatrix} x = a x_1^2 + 2b \, x_1 x_2 + c x_2^2
$$

The middle term is the **cross term**: $b$ is half its number. For example:

$$
M = \begin{bmatrix} 8 & -6 \\ -6 & 17 \end{bmatrix}, \quad 8 x_1^2 - 12 x_1 x_2 + 17 x_2^2
$$

**Along the eigenvectors, the cross term disappears.** With the [unit eigenvectors](concept:spectral-theorem) $q_1$, $q_2$ of $M$, and $s = q_1 \cdot x$, $t = q_2 \cdot x$:

$$
x^\top M x = \lambda_1 s^2 + \lambda_2 t^2
$$

Here $\lambda_1 = 20$ along $(-1, 2)$ and $\lambda_2 = 5$ along $(2, 1)$: $20s^2 + 5t^2$. For $x$ of length 1, $\lambda_{\min} \le x^\top M x \le \lambda_{\max}$.

The signs of the eigenvalues give the shape of the surface $z = x^\top M x$:

![Curves on which a form is 20 (thick) and 5 (thin); dashed: $-20$ and $-5$. Arrows: the half-axes for 20.](figure:shapes)

- **all positive**: a bowl (**positive definite**); all negative: a hill;
- **one is 0**, the rest positive: a trough, flat along that eigenvector (**positive semidefinite**);
- **both signs**: a saddle (**indefinite**).

For a bowl, $x^\top M x = k$ is an ellipse with the half-axes $\sqrt{k / \lambda}$. For $k = 20$: $\sqrt{20 / 20} = 1$ and $\sqrt{20 / 5} = 2$.

**The trap.** The long axis goes with the **small** eigenvalue.""",
    "vi": r"""**Dạng toàn phương (quadratic form)** $x^\top M x$ biến một vectơ $x$ thành một con số, nhờ một ma trận đối xứng $M$:

$$
x^\top \begin{bmatrix} a & b \\ b & c \end{bmatrix} x = a x_1^2 + 2b \, x_1 x_2 + c x_2^2
$$

Số hạng ở giữa là **số hạng chéo (cross term)**: $b$ bằng một nửa hệ số của nó. Chẳng hạn:

$$
M = \begin{bmatrix} 8 & -6 \\ -6 & 17 \end{bmatrix}, \quad 8 x_1^2 - 12 x_1 x_2 + 17 x_2^2
$$

**Dọc theo các vectơ riêng, số hạng chéo biến mất.** Với $q_1$, $q_2$ là các [vectơ riêng có độ dài 1](concept:spectral-theorem) của $M$, và $s = q_1 \cdot x$, $t = q_2 \cdot x$:

$$
x^\top M x = \lambda_1 s^2 + \lambda_2 t^2
$$

Ở đây $\lambda_1 = 20$ dọc theo $(-1, 2)$ và $\lambda_2 = 5$ dọc theo $(2, 1)$: $20s^2 + 5t^2$. Khi $x$ có độ dài 1, $\lambda_{\min} \le x^\top M x \le \lambda_{\max}$.

Dấu của các trị riêng cho biết hình dạng của mặt $z = x^\top M x$:

![Các đường mà trên đó dạng toàn phương bằng 20 (đậm) và 5 (mảnh); nét đứt: $-20$ và $-5$. Mũi tên: các bán trục ứng với 20.](figure:shapes)

- **đều dương**: cái bát (**xác định dương, positive definite**); đều âm: quả đồi;
- **một số bằng 0**, còn lại dương: cái máng, phẳng dọc theo vectơ riêng đó (**nửa xác định dương, positive semidefinite**);
- **có cả hai dấu**: yên ngựa (**không xác định, indefinite**).

Với cái bát, $x^\top M x = k$ là một hình elip có các bán trục (half-axis) $\sqrt{k / \lambda}$. Với $k = 20$: $\sqrt{20 / 20} = 1$ và $\sqrt{20 / 5} = 2$.

**Chỗ dễ sai.** Trục dài ứng với trị riêng **nhỏ**.""",
}

WORDS = {
    "en": ("bowl: $20s^2 + 5t^2$", "trough: $20s^2 + 0t^2$", "saddle: $20s^2 - 5t^2$"),
    "vi": ("cái bát: $20s^2 + 5t^2$", "cái máng: $20s^2 + 0t^2$", "yên ngựa: $20s^2 - 5t^2$"),
}


def figures(p, lang):
    """Level curves of three forms with the same eigenvectors: the first eigenvalue is 20, the second 5, 0 and -5."""
    panels = []
    for l2 in (5, 0, -5):
        # 20 along (-1, 2), l2 along (2, 1), both of length sqrt 5
        M = [[(4 * l2 + 20) / 5, (2 * l2 - 40) / 5], [(2 * l2 - 40) / 5, (l2 + 80) / 5]]
        f = Plane(x=(-2.2, 2.2), y=(-2.2, 2.2), scale=25, pad=1)
        f.line((0, 0), (2, 1), "light", width=1.2)
        f.line((0, 0), (-1, 2), "light", width=1.2)
        for k, width in ((20, 2), (5, 1)):
            f.level(M, k, "purple", width=width)
            if l2 < 0:
                f.level(M, -k, "purple", width=width, dashed=True)
        if l2 > 0:
            n = 5 ** 0.5
            f.arrow((0, 0), (-1 / n, 2 / n), "blue", width=2.2)
            f.arrow((0, 0), (4 / n, 2 / n), "orange", width=2.2)
        panels.append(f)
    return {"shapes": row(*panels, captions=WORDS[lang], gap=12)}

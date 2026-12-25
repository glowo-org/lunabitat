"""principal-direction: where a cloud of points spreads the most, as the top eigenvector of its covariance matrix."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Principal direction", "vi": "Hướng chính (principal direction)"}
ALSO = ["PCA", "principal component", "principal component analysis", "principal axis", "main axis", "main direction"]

TEXT = {
    "en": r"""The **principal direction** of a cloud of points is the direction along which it spreads the most. It is the eigenvector of the [covariance matrix](concept:covariance-and-correlation) with the largest eigenvalue.

An **[eigenvector](concept:eigenvalues-and-eigenvectors)** of a matrix is a direction that the matrix only stretches, and the **eigenvalue** is by how much. Here the eigenvalue is the variance of the points along that direction.

![The cloud's mean, its principal direction (green) and the other one (orange). Each arrow is one standard deviation long.](figure:cloud)

The covariance matrix $C$ of this cloud sends $(2, 1)$ to 6 times itself:

$$
C = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}, \qquad C \begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 12 \\ 6 \end{bmatrix}
$$

1. Subtract the mean from the points.
2. Compute their covariance matrix.
3. Call `np.linalg.eigh`. It sorts the eigenvalues from small to large, here 1 and 6, and holds the eigenvectors, of length 1, in **columns**: take the last.

The first column, at a right angle, is the direction of the smallest spread.

**The trap.** The sign is arbitrary: $(2, 1)$ and $(-2, -1)$ are the same direction. And one far-away point can turn it.""",
    "vi": r"""**Hướng chính** của một đám điểm là hướng mà đám điểm trải rộng nhất. Nó là vectơ riêng ứng với trị riêng lớn nhất của [ma trận hiệp phương sai](concept:covariance-and-correlation).

**[Vectơ riêng (eigenvector)](concept:eigenvalues-and-eigenvectors)** của một ma trận là một hướng mà ma trận chỉ kéo giãn chứ không làm lệch đi, còn **trị riêng (eigenvalue)** là số lần kéo giãn. Ở đây, trị riêng là phương sai của các điểm dọc theo hướng đó.

![Trung bình của đám điểm, hướng chính (xanh lá) và hướng còn lại (cam). Mỗi mũi tên dài bằng một độ lệch chuẩn.](figure:cloud)

Ma trận hiệp phương sai $C$ của đám điểm này biến $(2, 1)$ thành 6 lần chính nó:

$$
C = \begin{bmatrix} 5 & 2 \\ 2 & 2 \end{bmatrix}, \qquad C \begin{bmatrix} 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 12 \\ 6 \end{bmatrix}
$$

1. Trừ trung bình khỏi các điểm.
2. Tính ma trận hiệp phương sai của chúng.
3. Gọi `np.linalg.eigh`. Hàm này xếp các trị riêng từ nhỏ đến lớn, ở đây là 1 và 6, và đặt các vectơ riêng, có độ dài 1, vào các **cột**: lấy cột cuối cùng.

Cột đầu tiên, vuông góc với cột đó, là hướng mà đám điểm trải hẹp nhất.

**Chỗ dễ sai.** Dấu là tuỳ ý: $(2, 1)$ và $(-2, -1)$ là cùng một hướng. Và chỉ một điểm ở rất xa cũng có thể làm hướng chính xoay đi.""",
}

# around their mean, with the covariance matrix [[5, 2], [2, 2]] exactly
CLOUD = [(-3, -2), (-3, -1), (-1, -1), (0, -1), (0, 2), (1, 2), (2, 0), (4, 1)]
MEAN = (4, 3)


def figures(p, lang):
    """The cloud with both eigenvectors at its mean, each as long as the standard deviation along it."""
    f = Plane(x=(-0.3, 8.6), y=(-0.3, 5.8), scale=34, pad=14)
    f.grid()
    f.axes()
    at = lambda v, d: (MEAN[0] + d * v[0], MEAN[1] + d * v[1])
    long, short = (2 / 5 ** 0.5, 1 / 5 ** 0.5), (-1 / 5 ** 0.5, 2 / 5 ** 0.5)
    f.segment(at(long, -4.4), at(long, 4.9), "green", width=1.4, dashed=True)
    for x, y in CLOUD:
        f.point((MEAN[0] + x, MEAN[1] + y), r=4)
    f.arrow(MEAN, at(long, 6 ** 0.5), "green", width=2.6)
    f.arrow(MEAN, at(short, 1), "orange", width=2.6)
    f.point(MEAN, r=4.4, hollow=True)
    return {"cloud": f}

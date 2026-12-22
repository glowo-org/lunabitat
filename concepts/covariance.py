"""covariance: the mean product of two distances from the mean, its matrix for points, and the units it depends on."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Covariance", "vi": "Hiệp phương sai (covariance)"}
ALSO = ["covariance matrix", "correlation coefficient", "Pearson correlation", "np.cov"]

TEXT = {
    "en": r"""The **covariance** of two quantities says whether they rise and fall together. It is the mean of the products of their distances from their own means:

$$
\sigma_{xy} = \frac{1}{N} \sum_{i=1}^{N} (x_i - \mu_x)(y_i - \mu_y)
$$

Positive: they rise together. Negative: one rises as the other falls. Near 0: neither.

For example, $x = (1, 2, 4, 5)$ and $y = (1, 3, 2, 6)$ both have the mean 3. The products are $4, 0, -1, 6$, so the covariance is $9 / 4 = 2.25$.

![Each product as a rectangle from the means (dashed): positive in blue, negative in red.](figure:products)

The covariance of a quantity with itself is its [variance](concept:variance), here 2.5 and 3.5. For points $(x, y)$, both variances and the covariance make the **covariance matrix**:

$$
\begin{bmatrix} \sigma_x^2 & \sigma_{xy} \\ \sigma_{xy} & \sigma_y^2 \end{bmatrix} = \begin{bmatrix} 2.5 & 2.25 \\ 2.25 & 3.5 \end{bmatrix}
$$

`np.cov` wants one **row** per quantity: for an `(N, 2)` array of points, pass its transpose. It divides by ${N - 1}$ unless you pass `ddof=0`.

**The trap.** Its size depends on the units: with $x$ in centimetres instead of metres, it is 100 times larger. Divided by both standard deviations, it is the **correlation**, from $-1$ to $1$: here 0.76.""",
    "vi": r"""**Hiệp phương sai** của hai đại lượng cho biết chúng có cùng tăng cùng giảm hay không. Lấy độ lệch của mỗi đại lượng so với trung bình của nó, nhân hai độ lệch với nhau, rồi tính trung bình của các tích:

$$
\sigma_{xy} = \frac{1}{N} \sum_{i=1}^{N} (x_i - \mu_x)(y_i - \mu_y)
$$

Dương: chúng cùng tăng. Âm: đại lượng này tăng thì đại lượng kia giảm. Gần 0: không theo chiều nào.

Ví dụ, $x = (1, 2, 4, 5)$ và $y = (1, 3, 2, 6)$ đều có trung bình là 3. Các tích là $4, 0, -1, 6$, nên hiệp phương sai là $9 / 4 = 2.25$.

![Mỗi tích là một hình chữ nhật tính từ hai trung bình (nét đứt): dương màu xanh dương, âm màu đỏ.](figure:products)

Hiệp phương sai của một đại lượng với chính nó là [phương sai](concept:variance) của nó, ở đây là 2.5 và 3.5. Với các điểm $(x, y)$, hai phương sai và hiệp phương sai tạo thành **ma trận hiệp phương sai**:

$$
\begin{bmatrix} \sigma_x^2 & \sigma_{xy} \\ \sigma_{xy} & \sigma_y^2 \end{bmatrix} = \begin{bmatrix} 2.5 & 2.25 \\ 2.25 & 3.5 \end{bmatrix}
$$

`np.cov` cần mỗi đại lượng là một **hàng**: với mảng điểm `(N, 2)`, hãy truyền vào chuyển vị của nó. Hàm này chia cho ${N - 1}$, trừ khi bạn truyền `ddof=0`.

**Chỗ dễ sai.** Độ lớn của nó phụ thuộc vào đơn vị: đổi $x$ từ mét sang xentimét thì nó lớn gấp 100 lần. Chia nó cho cả hai độ lệch chuẩn thì được **hệ số tương quan (correlation)**, từ $-1$ đến $1$: ở đây là 0.76.""",
}

XS, YS = [1, 2, 4, 5], [1, 3, 2, 6]


def figures(p, lang):
    """Four points, and the rectangle each one spans with the two means."""
    mx, my = sum(XS) / len(XS), sum(YS) / len(YS)
    f = Plane(x=(-0.3, 6.5), y=(-0.3, 6.7), scale=34, pad=14)
    f.grid()
    f.axes()
    f.segment((mx, 0), (mx, 6.6), "gray", width=1.4, dashed=True)
    f.segment((0, my), (6.4, my), "gray", width=1.4, dashed=True)
    f.label((mx, 0), f"{mx:g}", "gray", offset=(0, 12))
    f.label((0, my), f"{my:g}", "gray", offset=(-10, 0))
    for x, y in zip(XS, YS):
        product = (x - mx) * (y - my)
        ink = "blue" if product > 0 else "red" if product < 0 else "gray"
        if product:
            f.polygon([(mx, my), (x, my), (x, y), (mx, y)], ink, width=1.2)
            f.label(((x + mx) / 2, (y + my) / 2), f"{product:g}", ink)
        else:
            f.label((x, y), "0", ink, offset=(0, -14))
        f.point((x, y), r=4)
    return {"products": f}

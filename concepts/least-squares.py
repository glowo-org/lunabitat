"""least-squares: the line, or any model, whose squared errors add up to the least, and what the square does to a far point."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Least squares", "vi": "Bình phương tối thiểu (least squares)"}
ALSO = ["linear regression", "line fit", "line fitting", "polyfit", "lstsq", "normal equations"]

TEXT = {
    "en": r"""**Least squares** fits a line, or another model, to points: it takes the one with the smallest sum of squared errors.

For a line $y = m x + q$, the error (**residual**) of a point is its vertical distance to the line. Square the errors, add them, and take the $m$ and $q$ that make the sum smallest:

$$
\min_{m, \, q} \; \sum_{i=1}^{N} \bigl( y_i - (m x_i + q) \bigr)^2
$$

For example, the points $(1, 3)$, $(2, 1)$, $(3, 5)$, $(4, 5)$ give the line $y = x + 1$. Its squared errors add up to 6; those of $y = x + 2$, to 10.

![Each error as the side of a square. No other line has a smaller total area.](figure:squares)

`np.polyfit(x, y, 1)` returns $m$ and $q$. In general, the best unknowns $u$ in $A u \approx b$ (for a line, $A$ has the columns $x$ and 1) solve the **normal equations** $A^\top A\,u = A^\top b$; `np.linalg.lstsq(A, b)[0]` returns them.

**The trap.** Squared, one error of 10 counts as much as 100 errors of 1. So a single far-away point can pull the whole line towards it.""",
    "vi": r"""**Bình phương tối thiểu** khớp một đường thẳng, hoặc một mô hình khác, với các điểm: nó chọn đường (hay mô hình) có tổng bình phương sai số nhỏ nhất.

Với đường thẳng $y = m x + q$, **sai số (residual)** của một điểm là khoảng cách từ điểm đó đến đường thẳng theo phương thẳng đứng. Bình phương các sai số, cộng lại, rồi chọn $m$ và $q$ sao cho tổng nhỏ nhất:

$$
\min_{m, \, q} \; \sum_{i=1}^{N} \bigl( y_i - (m x_i + q) \bigr)^2
$$

Ví dụ, các điểm $(1, 3)$, $(2, 1)$, $(3, 5)$, $(4, 5)$ cho đường thẳng $y = x + 1$. Tổng bình phương sai số của nó là 6; của đường ${y = x + 2}$ là 10.

![Mỗi sai số là cạnh của một hình vuông. Không đường thẳng nào khác có tổng diện tích nhỏ hơn.](figure:squares)

`np.polyfit(x, y, 1)` trả về $m$ và $q$. Tổng quát hơn, với $A u \approx b$ (nếu là đường thẳng thì $A$ có hai cột là $x$ và 1), các ẩn $u$ tốt nhất là nghiệm của **hệ phương trình chuẩn (normal equations)** $A^\top A\,u = A^\top b$; `np.linalg.lstsq(A, b)[0]` trả về nghiệm đó.

**Chỗ dễ sai.** Vì có bình phương, một sai số bằng 10 có sức nặng ngang với 100 sai số bằng 1. Vì vậy chỉ một điểm ở rất xa cũng có thể kéo cả đường thẳng về phía nó.""",
}

POINTS = [(1, 3), (2, 1), (3, 5), (4, 5)]
M, Q = 1, 1  # their least-squares line


def figures(p, lang):
    """The points, their line, and each error as a square on the side away from the line."""
    f = Plane(x=(-0.3, 5.6), y=(-0.3, 6.6), scale=36, pad=14)
    f.grid()
    f.axes()
    f.segment((0, Q), (5.3, M * 5.3 + Q), "green", width=2.2)
    f.label((5.3, M * 5.3 + Q), "y = x + 1", "green", offset=(-14, -4), anchor="end")
    for x, y in POINTS:
        error = y - (M * x + Q)
        if error:
            side = x - error  # left of a point above the line, right of one below it
            f.polygon([(x, y), (x, y - error), (side, y - error), (side, y)], "blue", width=1.2)
            f.label(((x + side) / 2, y - error / 2), f"{error ** 2:g}", "blue")
            f.segment((x, y), (x, y - error), "blue", width=2.6)
        f.point((x, y), r=4)
    return {"squares": f}

"""line-normal-form: a line as rho = x cos(theta) + y sin(theta), the direction of its normal and its distance from the origin."""
import math

from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Normal form of a line", "vi": "Dạng pháp tuyến của đường thẳng (normal form)"}
ALSO = ["Hesse normal form", "rho and theta", "rho theta", "polar form of a line", "line in polar coordinates",
        "unit normal"]

TEXT = {
    "en": r"""The **normal form** describes a line by two numbers: the direction $\theta$ at a right angle to it, and its distance $\rho$ from the origin. The line holds the points $(x, y)$ with

$$
\rho = x \cos\theta + y \sin\theta
$$

The [unit vector](concept:unit-circle) $n = (\cos\theta, \sin\theta)$ is the **normal** of the line. The sum says how far $(x, y)$ reaches [along $n$](concept:vector-projection), and that is the same for every point of the line. The point nearest to the origin is $\rho \, n$.

![With $n = (0.6, 0.8)$ and $\rho = 5$, on an image ($y$ down). Check $(7, 1)$: $0.6 \cdot 7 + 0.8 \cdot 1 = 5$.](figure:line)

The angle goes from the $x$ axis towards the $y$ axis: clockwise on an image, counter-clockwise with $y$ up.

**Why not $y = m x + b$?** A vertical line has no slope $m$. In normal form, $x = 5$ is simply $\theta = 0$, $\rho = 5$.

**The trap.** $\theta$ is the direction of the normal, not of the line. And $(\rho, \theta)$ and $(-\rho, \theta + \pi)$ are the same line. So one usually keeps $0 \le \theta < \pi$ and lets $\rho$ be negative.""",
    "vi": r"""**Dạng pháp tuyến (normal form)** mô tả một đường thẳng bằng hai số: góc $\theta$ của hướng vuông góc với nó, và khoảng cách $\rho$ từ gốc toạ độ tới nó. Đường thẳng gồm các điểm $(x, y)$ có

$$
\rho = x \cos\theta + y \sin\theta
$$

[Vectơ đơn vị](concept:unit-circle) $n = (\cos\theta, \sin\theta)$ là **pháp tuyến (normal)** của đường thẳng. Tổng ở trên cho biết $(x, y)$ đi được bao xa [theo hướng $n$](concept:vector-projection), và mọi điểm của đường thẳng đều cho cùng một số. Điểm gần gốc toạ độ nhất là $\rho \, n$.

![Với $n = (0.6, 0.8)$ và $\rho = 5$, trên một bức ảnh ($y$ hướng xuống). Thử với $(7, 1)$: $0.6 \cdot 7 + 0.8 \cdot 1 = 5$.](figure:line)

Góc được đếm từ trục $x$ về phía trục $y$: cùng chiều kim đồng hồ trên ảnh, ngược chiều kim đồng hồ khi $y$ hướng lên.

**Sao không dùng $y = m x + b$?** Đường thẳng đứng không có hệ số góc $m$. Ở dạng pháp tuyến, $x = 5$ chỉ đơn giản là $\theta = 0$, $\rho = 5$.

**Chỗ dễ sai.** $\theta$ là hướng của pháp tuyến, không phải hướng của đường thẳng. Ngoài ra, $(\rho, \theta)$ và $(-\rho, \theta + \pi)$ là cùng một đường thẳng. Vì vậy người ta thường giữ $0 \le \theta < \pi$ và cho phép $\rho$ âm.""",
}

N, RHO, ON = (0.6, 0.8), 5, (7, 1)


def figures(p, lang):
    """A line on a screen with its normal from the origin, the distance rho, the angle theta, and one point to check."""
    foot = (RHO * N[0], RHO * N[1])
    f = Plane(x=(-0.8, 9.4), y=(-0.8, 7.2), y_down=True, scale=33, pad=6)
    f.grid()
    f.axes(names=("", "y"))
    f.label((9.4, 0), "x", "gray", offset=(-6, 14))
    f.line_abc((*N, -RHO), "blue", width=2.6)
    f.segment((0, 0), foot, "orange", width=1.8, dashed=True)
    f.arrow((0, 0), N, "orange", width=2.8)
    f.right_angle(foot, (0, 0), ON, size=10)
    f.turn_arrow((0, 0), 1.75, 0, math.degrees(math.atan2(N[1], N[0])), "gray")
    f.label((1.9, 0.95), "\\theta", "gray", offset=(4, 0))
    f.label(N, "n", "orange", offset=(-13, 3))
    f.label((foot[0] * 0.72, foot[1] * 0.72), "\\rho = 5", "orange", offset=(-30, 6))
    f.point(foot, r=4.2)
    f.label(foot, "(3, 4)", offset=(10, 14), anchor="start")
    f.point(ON, r=4.2)
    f.label(ON, "(7, 1)", offset=(8, 16), anchor="start")
    f.point((0, 0), r=3.4)
    return {"line": f}

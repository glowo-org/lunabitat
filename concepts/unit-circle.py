"""unit-circle: the point at an angle is (cos, sin); the values worth knowing by heart, and the signs in each quarter."""
from math import cos, radians, sin

from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Unit circle", "vi": "Đường tròn đơn vị (unit circle)"}
ALSO = ["sine and cosine", "sin and cos", "special angles", "trigonometric circle"]

TEXT = {
    "en": r"""The **unit circle** is the circle of radius 1 around the origin. Its point at the angle $\alpha$ is $(\cos\alpha, \sin\alpha)$: the cosine is its $x$, the sine its $y$.

The angle starts at the positive $x$ axis and opens towards the positive $y$ axis: counter-clockwise with $y$ up, clockwise on a screen ($y$ down).

$$
\begin{array}{c|ccccc}
\alpha & 0^\circ & 30^\circ & 45^\circ & 60^\circ & 90^\circ \\ \hline
\cos\alpha & 1 & \tfrac{\sqrt3}{2} & \tfrac{\sqrt2}{2} & \tfrac12 & 0 \\[0.3em]
\sin\alpha & 0 & \tfrac12 & \tfrac{\sqrt2}{2} & \tfrac{\sqrt3}{2} & 1
\end{array}
$$

![Four points, each $30^\circ$ away from the $x$ axis ($y$ up).](figure:quarters)

**The other quarters.** Take the angle to the nearer half of the $x$ axis, read both values, set the signs: $x$ is negative from $90^\circ$ to $270^\circ$, $y$ from $180^\circ$ to $360^\circ$. For example, $150^\circ$ is $30^\circ$ away from the negative half: $\left(-\tfrac{\sqrt3}{2}, \tfrac12\right)$.

A negative angle goes the other way round: $-30^\circ$ is $330^\circ$.

**The trap.** $\cos 30^\circ$ is not $\tfrac12$. At $30^\circ$ the point is further along $x$ than along $y$, so the cosine is the larger one: $\tfrac{\sqrt3}{2} \approx 0.87$.""",
    "vi": r"""**Đường tròn đơn vị (unit circle)** là đường tròn bán kính 1 có tâm ở gốc toạ độ. Điểm ứng với góc $\alpha$ trên đường tròn là $(\cos\alpha, \sin\alpha)$: cos là $x$ của điểm, sin là $y$.

Góc được đếm từ chiều dương của trục $x$ về phía chiều dương của trục $y$: ngược chiều kim đồng hồ khi $y$ hướng lên, cùng chiều kim đồng hồ trên màn hình ($y$ hướng xuống).

$$
\begin{array}{c|ccccc}
\alpha & 0^\circ & 30^\circ & 45^\circ & 60^\circ & 90^\circ \\ \hline
\cos\alpha & 1 & \tfrac{\sqrt3}{2} & \tfrac{\sqrt2}{2} & \tfrac12 & 0 \\[0.3em]
\sin\alpha & 0 & \tfrac12 & \tfrac{\sqrt2}{2} & \tfrac{\sqrt3}{2} & 1
\end{array}
$$

![Bốn điểm, điểm nào cũng cách trục $x$ một góc $30^\circ$ ($y$ hướng lên).](figure:quarters)

**Ba góc phần tư còn lại.** Lấy góc tới nửa trục $x$ gần hơn, tra hai giá trị của góc đó, rồi đặt dấu: $x$ âm từ $90^\circ$ đến $270^\circ$, $y$ âm từ $180^\circ$ đến $360^\circ$. Ví dụ, $150^\circ$ cách nửa âm của trục $x$ một góc $30^\circ$, nên điểm là $\left(-\tfrac{\sqrt3}{2}, \tfrac12\right)$.

Góc âm thì đi theo chiều ngược lại: $-30^\circ$ chính là $330^\circ$.

**Chỗ dễ sai.** $\cos 30^\circ$ không phải là $\tfrac12$. Ở góc $30^\circ$, điểm đi theo trục $x$ xa hơn theo trục $y$, nên cos là số lớn hơn: $\tfrac{\sqrt3}{2} \approx 0.87$.""",
}


def figures(p, lang):
    """The circle, the point at 30 degrees with its cosine and sine, and its three mirror images."""
    f = Plane(x=(-1.36, 1.36), y=(-1.2, 1.24), scale=116, pad=8)
    at = lambda deg, r=1.0: (r * cos(radians(deg)), r * sin(radians(deg)))
    f.arrow((-1.25, 0), (1.3, 0), "gray", width=1.2)
    f.arrow((0, -1.15), (0, 1.2), "gray", width=1.2)
    f.label((1.3, 0), "x", "gray", offset=(4, 13))
    f.label((0, 1.2), "y", "gray", offset=(-12, 4))
    f.turn_arrow((0, 0), 1, 0, 360, "ink", width=1.4, head=False)
    corners = [at(d) for d in (30, 150, 210, 330)]
    for a, b in zip(corners, corners[1:] + corners[:1]):
        f.segment(a, b, "light", width=1.4, dashed=True)
    for d, signs in ((30, "(+, +)"), (150, "(-, +)"), (210, "(-, -)"), (330, "(+, -)")):
        q = at(d)
        f.segment((0, 0), q, "ink" if d == 30 else "light", width=1.6)
        f.point(q, r=4)
        f.label(at(d, 1.17), f"{d}°")
        f.label((0.36 if q[0] > 0 else -0.36, 0.72 if q[1] > 0 else -0.72), signs, "gray")
    x, y = at(30)
    f.segment((0, 0), (x, 0), "blue", width=3)
    f.segment((x, 0), (x, y), "orange", width=3)
    f.label((x / 2, 0), r"cos $\alpha$", "blue", offset=(0, 14), upright=True)
    f.label((x, y / 2), r"sin $\alpha$", "orange", offset=(-6, 4), anchor="end", upright=True)
    f.turn_arrow((0, 0), 0.24, 0, 30, "ink", width=1.4, head=False)
    f.label(at(15, 0.33), r"\alpha")
    return {"quarters": f}

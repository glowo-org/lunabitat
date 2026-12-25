"""fixed-point-iteration: x = g(x) repeated, when it converges and how fast, and what the last step does not tell."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Fixed-point iteration", "vi": "Phép lặp điểm bất động (fixed-point iteration)"}
ALSO = ["fixed point", "successive substitution", "contraction", "contraction mapping", "linear convergence",
        "convergence rate"]

TEXT = {
    "en": r"""**Fixed-point iteration** solves an equation by repeating one step. Write the equation as $x = g(x)$, guess a start $x_0$, and compute

$$
x_{k+1} = g(x_k)
$$

until $x$ no longer changes: then it solves the equation. $x$ may also be a vector.

For example, $x^2 - 4x + 3 = 0$ is the same as $x = (x^2 + 3)/4$. From $x_0 = 0$ come $0.75, 0.891, 0.948, 0.975, \dots$, closer and closer to the solution 1.

![To the curve: compute $g(x)$. Across to the line: the next $x$. Orange starts at 2.8, close to 3, and still goes to 1.](figure:steps)

**It converges** where $g$ brings points closer together: at the solution, the slope $q = \lvert g'(x) \rvert$ must be below 1. Near it, each round multiplies the error by about $q$: here by $0.5$. At the other solution, 3, $q = 1.5$, so the steps lead away. (Written as $x = \sqrt{4x - 3}$, the same equation leads to 3.)

**The trap.** The error that is left is not the last step. It can be $\frac{q}{1 - q}$ times the step: as large as the step for $q = 0.5$, 9 times as large for $q = 0.9$.""",
    "vi": r"""**Phép lặp điểm bất động (fixed-point iteration)** giải một phương trình bằng cách lặp lại một bước. Viết phương trình thành $x = g(x)$, đoán một giá trị ban đầu $x_0$, rồi tính

$$
x_{k+1} = g(x_k)
$$

cho đến khi $x$ không đổi nữa: lúc đó nó là nghiệm. $x$ cũng có thể là một vectơ.

Ví dụ, $x^2 - 4x + 3 = 0$ cũng chính là $x = (x^2 + 3)/4$. Bắt đầu từ $x_0 = 0$, ta lần lượt được $0.75, 0.891, 0.948, 0.975, \dots$, ngày càng gần nghiệm 1.

![Đi dọc tới đường cong: tính $g(x)$. Đi ngang tới đường thẳng: được $x$ tiếp theo. Màu cam bắt đầu từ 2.8, sát nghiệm 3, mà vẫn đi về 1.](figure:steps)

**Phép lặp hội tụ (converge)** ở nơi $g$ kéo các điểm lại gần nhau: tại nghiệm, độ dốc $q = \lvert g'(x) \rvert$ phải nhỏ hơn 1. Ở gần nghiệm, mỗi vòng nhân sai số với khoảng $q$: ở đây là $0.5$. Tại nghiệm kia, 3, $q = 1.5$, nên các bước đi ra xa nó. (Nếu viết thành $x = \sqrt{4x - 3}$, cùng phương trình đó lại dẫn về 3.)

**Chỗ dễ sai.** Sai số còn lại không phải là độ dài của bước cuối. Nó có thể gấp $\frac{q}{1 - q}$ lần bước đó: bằng đúng bước đó khi $q = 0.5$, gấp 9 lần khi $q = 0.9$.""",
}


def g(x):
    return (x * x + 3) / 4


def figures(p, lang):
    """The curve g and the line y = x: stairs from 0 up to the solution 1, and from 2.8 away from the solution 3."""
    f = Plane(x=(0, 3.3), y=(0, 3.3), scale=92, pad=24)
    f.axes(names=("", ""))
    f.segment((0, 0), (3.3, 3.3), "gray", width=1.6)
    xs = [k * 3.13 / 60 for k in range(61)]
    for a, b in zip(xs, xs[1:]):
        f.segment((a, g(a)), (b, g(b)), "blue", width=2.2)
    for x, rounds, color in ((0, 5, "green"), (2.8, 12, "orange")):
        f.point((x, x), color=color, r=3.6)
        for _ in range(rounds):
            y = g(x)
            f.segment((x, x), (x, y), color, width=1.8)
            f.segment((x, y), (y, y), color, width=1.8)
            x = y
    for s in (1, 3):
        f.segment((s, 0), (s, s), "gray", width=1.1, dashed=True)
        f.point((s, s), r=4)
        f.label((s, 0), str(s), offset=(0, 13))
    f.label((0, 0), "x_0", "green", offset=(0, 13))
    f.label((2, g(2)), "g(x)", "blue", offset=(22, 14))
    f.label((2, 2), "y = x", "gray", offset=(-26, -8))
    return {"steps": f}

"""newtons-method: f(x) = 0 by going, in each round, to where the tangent is 0; with several equations, a linear system a round."""
from draw import Graph

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Newton's method", "vi": "Phương pháp Newton (Newton's method)"}
ALSO = ["Newton-Raphson", "Newton-Raphson method", "Newton iteration", "Newton step", "tangent method", "root finding", "quadratic convergence"]

TEXT = {
    "en": r"""**Newton's method** solves $f(x) = 0$ in rounds: put the [tangent](concept:derivative-as-slope) in the place of the function, and go to where the tangent is 0.

$$
x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}
$$

$f(x) = x^2 - 4x + 3$ at $x_0 = 0$ has the value 3 and the slope $-4$, so $x_1 = 0 + \frac34 = 0.75$. Then come $0.975$, $0.9997$, $0.99999995$: the solution is 1.

![Green: from 0, two rounds. Orange: from 2.25, where the curve is almost flat, one round goes to 4.125.](figure:tangents)

Near a solution where the slope is not 0, each round about doubles the right digits. [Fixed-point iteration](concept:fixed-point-iteration) needs more rounds, but no slopes.

**Several equations** in as many unknowns: the slope becomes the matrix $J$ of all slopes (row $i$: those of $f_i$, one per unknown). Each round [solves a linear system](concept:gaussian-elimination) for the step $s$:

$$
J s = -f(x_k) \qquad x_{k+1} = x_k + s
$$

To solve $F(x) = c$, take $f(x) = F(x) - c$.

**The trap.** A flat slope makes a huge step; at slope 0, you divide by 0. From a bad start, you may reach another solution (orange goes to 3), or none.""",
    "vi": r"""**Phương pháp Newton (Newton's method)** giải $f(x) = 0$ qua từng vòng: thay hàm số bằng [tiếp tuyến (tangent)](concept:derivative-as-slope) của nó, rồi đi tới chỗ tiếp tuyến bằng 0.

$$
x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}
$$

Ví dụ, $f(x) = x^2 - 4x + 3$ tại $x_0 = 0$ có giá trị 3 và độ dốc $-4$, nên $x_1 = 0 + \frac34 = 0.75$. Tiếp theo là $0.975$, $0.9997$, $0.99999995$: nghiệm là 1.

![Xanh lá: từ 0, hai vòng. Cam: từ 2.25, nơi đường cong gần như nằm ngang, một vòng đã đi tới 4.125.](figure:tangents)

Ở gần một nghiệm có độ dốc khác 0, cứ mỗi vòng, số chữ số đúng tăng khoảng gấp đôi. [Phép lặp điểm bất động](concept:fixed-point-iteration) cần nhiều vòng hơn, nhưng không cần độ dốc.

**Nhiều phương trình** với bấy nhiêu ẩn: độ dốc trở thành ma trận $J$ gồm mọi độ dốc (hàng $i$ là các độ dốc của $f_i$, mỗi ẩn một số). Mỗi vòng [giải một hệ phương trình tuyến tính](concept:gaussian-elimination) để tìm bước $s$:

$$
J s = -f(x_k) \qquad x_{k+1} = x_k + s
$$

Để giải $F(x) = c$, lấy $f(x) = F(x) - c$.

**Chỗ dễ sai.** Độ dốc gần 0 tạo ra một bước rất lớn; độ dốc bằng 0 thì phải chia cho 0. Nếu bắt đầu ở chỗ không tốt, bạn có thể tới một nghiệm khác (màu cam đi tới 3), hoặc không tới nghiệm nào.""",
}


def f(x):
    return x * x - 4 * x + 3


def slope(x):
    return 2 * x - 4


def figures(p, lang):
    """The parabola with zeros at 1 and 3: two tangents from 0 that close in on 1, and one from its flat part."""
    g = Graph((-0.25, 4.4), (-1.35, 3.5), (330, 220), names=("", "$f(x)$"), yticks=(0,))
    g.segment((-0.25, 0), (4.4, 0), "ink", width=1.2)
    g.curve(f, color="blue", width=2.2)
    for start, rounds, color in ((0, 2, "green"), (2.25, 1, "orange")):
        x = start
        for _ in range(rounds):
            nxt = x - f(x) / slope(x)
            g.segment((x, 0), (x, f(x)), color, width=1.3, dashed=True)
            g.segment((x, f(x)), (nxt, 0), color, width=2)
            g.point((x, f(x)), color=color, r=3.8)
            x = nxt
        g.point((x, 0), color=color, r=3.4)
    for s, side in ((1, 7), (3, -7)):
        g.point((s, 0), r=4, hollow=True)
        g.label((s, 0), str(s), offset=(side, -13))
    g.label((0, 0), "x_0", "green", offset=(0, 14))
    g.label((0.75, 0), "x_1", "green", offset=(-3, 14))
    g.label((2.25, 0), "2.25", "orange", offset=(0, -13))
    g.label((4.125, 0), "4.125", "orange", offset=(0, 14))
    return {"tangents": g}

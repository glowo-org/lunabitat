"""derivative-as-slope: how much the output changes for each unit of a small change of the input, the number the slopes settle on."""
from draw import Graph

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Derivative", "vi": "Đạo hàm (derivative)"}
ALSO = ["first derivative", "rate of change", "tangent line", "slope of a curve", "slope of the tangent", "difference quotient"]

TEXT = {
    "en": r"""The **derivative** of a function $f$ at $x$ says how much the output changes for each unit of a small change of the input. It is the **slope** of the curve at $x$, written $f'(x)$ or $\frac{df}{dx}$.

The slope over a step $h$ is the change of the output, divided by $h$:

$$
\frac{f(x + h) - f(x)}{h}
$$

As $h$ shrinks towards 0, these slopes settle on one number, $f'(x)$.

For $f(x) = x^2$ at $x = 3$, the steps 2, 0.1 and 0.01 give slopes 8, 6.1 and 6.01. So $f'(3) = 6$.

![Dashed: over the step $h = 2$ the output grows by 16, a slope of 8. Green: the **tangent**, the line of slope 6 through the same point. Near 3 it almost agrees with the curve.](figure:tangent)

A small step times the slope is about the change of the output:

$$
f(x + h) - f(x) \approx f'(x) \cdot h
$$

From 3 to 3.02, $x^2$ grows by about $6 \cdot 0.02 = 0.12$. With a negative slope, the output falls.

**The trap.** The slope belongs to one $x$: at 1, it is 2. So $f'$ is a function, here $2x$. Its derivative is the **second derivative**, $f''$.""",
    "vi": r"""**Đạo hàm (derivative)** của hàm số $f$ tại $x$ cho biết đầu ra thay đổi bao nhiêu trên mỗi đơn vị thay đổi của đầu vào, khi thay đổi đó nhỏ. Nó là **độ dốc (slope)** của đường cong tại $x$, viết là $f'(x)$ hoặc $\frac{df}{dx}$.

Độ dốc trên một bước $h$ là thay đổi của đầu ra, chia cho $h$:

$$
\frac{f(x + h) - f(x)}{h}
$$

Khi $h$ nhỏ dần về 0, các độ dốc này tiến dần về một con số, $f'(x)$.

Với $f(x) = x^2$ tại $x = 3$, các bước 2, 0.1 và 0.01 cho độ dốc 8, 6.1 và 6.01. Vậy $f'(3) = 6$.

![Nét đứt: trên bước $h = 2$, đầu ra tăng 16, tức là độ dốc 8. Xanh lá: **tiếp tuyến (tangent)**, đường thẳng có độ dốc 6 đi qua cùng điểm đó. Gần 3, nó gần như trùng với đường cong.](figure:tangent)

Một bước nhỏ nhân với độ dốc thì gần bằng thay đổi của đầu ra:

$$
f(x + h) - f(x) \approx f'(x) \cdot h
$$

Từ 3 đến 3.02, $x^2$ tăng khoảng $6 \cdot 0.02 = 0.12$. Khi độ dốc âm, đầu ra giảm.

**Chỗ dễ sai.** Mỗi $x$ có độ dốc riêng: tại 1, độ dốc là 2. Vậy $f'$ cũng là một hàm số, ở đây là $2x$. Đạo hàm của nó là **đạo hàm cấp hai (second derivative)**, $f''$.""",
}

WORDS = {
    "en": {"slope": "slope {m}"},
    "vi": {"slope": "độ dốc {m}"},
}

AT, STEP = 3, 2


def figures(p, lang):
    """x^2 near 3: a step to the right and what the output gains, the slope between the two points, and the tangent."""
    words, f = WORDS[lang], lambda x: x * x
    a, b, m = (AT, f(AT)), (AT + STEP, f(AT + STEP)), 2 * AT
    line = lambda x: a[1] + m * (x - AT)
    g = Graph((1.5, 5.4), (0, 28), (310, 240), names=("$x$", "$f(x) = x^2$"), xticks=(2, 3, 4, 5), yticks=(0, 4, 9, 16, 25))
    g.curve(f, 1.5, 28 ** 0.5, "blue", width=2.2)
    g.segment((1.5, line(1.5)), (5.4, line(5.4)), "green", width=1.8)
    g.segment(a, b, "gray", width=1.6, dashed=True)
    g.segment(a, (b[0], a[1]), "orange", width=2.4)
    g.segment((b[0], a[1]), b, "purple", width=2.4)
    g.label(((a[0] + b[0]) / 2, a[1]), f"h = {STEP}", "orange", offset=(0, 14))
    g.label((b[0], (a[1] + b[1]) / 2), str(b[1] - a[1]), "purple", offset=(6, 4), anchor="start")
    g.point(a, r=4)
    g.point(b, r=4)
    g.note((4.1, a[1] + 8 * 1.1), words["slope"].format(m=(b[1] - a[1]) // STEP), "gray", offset=(-8, -8), anchor="end")
    g.note((2.1, line(2.1)), words["slope"].format(m=m), "green", offset=(8, 10), anchor="start")
    return {"tangent": g}

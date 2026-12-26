"""taylor-approximation: near a point, a function is about its value, plus slope times step, plus half the second derivative times the step squared."""
from draw import Graph

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Taylor approximation", "vi": "Xấp xỉ Taylor (Taylor approximation)"}
ALSO = ["Taylor series", "Taylor expansion", "Taylor polynomial", "first-order approximation", "second-order approximation",
        "to first order", "linearization", "linearisation", "linearize", "linearise", "linear approximation"]

TEXT = {
    "en": r"""A **Taylor approximation** puts a line or a parabola in the place of a function near a point. For a small step $h$ from $x$:

$$
f(x + h) \approx f(x) + f'(x)\,h + \tfrac{1}{2} f''(x)\,h^2
$$

This is the value, plus the [slope](concept:derivative-as-slope) times the step, plus half the slope of the slope (the **second derivative**) times the step squared.

**To first order** means the line alone, $f(x) + f'(x)\,h$. The rest is dropped, because for a small $h$, $h^2$ is much smaller still.

For example, $f(x) = x^3$ at $x = 1$ has the value 1, the slope $3x^2 = 3$ and the second derivative $6x = 6$. So $(1 + h)^3 \approx 1 + 3h + 3h^2$. For $h = 0.1$, the line gives 1.3 and the parabola 1.33. The true value is 1.331.

![Near 1, the line (green) follows the curve (blue), and the parabola (purple) follows it longer.](figure:near)

**With several inputs**, each has a slope of its own, taken while the others stay fixed. To first order:

$$
f(x + u,\; y + v) \approx f(x, y) + \frac{\partial f}{\partial x}\,u + \frac{\partial f}{\partial y}\,v
$$

**The trap.** All slopes are taken at the start, $x$, not at $x + h$.""",
    "vi": r"""**Xấp xỉ Taylor (Taylor approximation)** thay một hàm số, ở gần một điểm, bằng một đường thẳng hoặc một parabol. Với một bước nhỏ $h$ kể từ $x$:

$$
f(x + h) \approx f(x) + f'(x)\,h + \tfrac{1}{2} f''(x)\,h^2
$$

Đó là giá trị, cộng với [độ dốc](concept:derivative-as-slope) nhân với bước, cộng với một nửa độ dốc của độ dốc (**đạo hàm cấp hai, second derivative**) nhân với bình phương của bước.

**Xấp xỉ bậc nhất (to first order)** là chỉ lấy đường thẳng, $f(x) + f'(x)\,h$. Phần còn lại bị bỏ đi, vì khi $h$ nhỏ thì $h^2$ còn nhỏ hơn nhiều.

Ví dụ, $f(x) = x^3$ tại $x = 1$ có giá trị 1, độ dốc $3x^2 = 3$ và đạo hàm cấp hai $6x = 6$. Vậy ${(1 + h)^3} \approx 1 + 3h + 3h^2$. Với $h = 0.1$, đường thẳng cho 1.3 và parabol cho 1.33. Giá trị thật là 1.331.

![Gần 1, đường thẳng (xanh lá) đi sát đường cong (xanh dương), và parabol (tím) đi sát nó lâu hơn.](figure:near)

**Với nhiều đầu vào**, mỗi đầu vào có một độ dốc riêng, tính khi các đầu vào khác giữ nguyên. Xấp xỉ bậc nhất là:

$$
f(x + u,\; y + v) \approx f(x, y) + \frac{\partial f}{\partial x}\,u + \frac{\partial f}{\partial y}\,v
$$

**Chỗ dễ sai.** Mọi độ dốc đều lấy tại điểm xuất phát $x$, không phải tại $x + h$.""",
}

WORDS = {
    "en": {"line": "line", "parabola": "parabola"},
    "vi": {"line": "đường thẳng", "parabola": "parabol"},
}


def figures(p, lang):
    """x^3 near 1, with its tangent and its parabola there."""
    w = WORDS[lang]
    f = Graph((0, 2.1), (-1, 6), (310, 230), names=("$x$", ""), xticks=(0, 0.5, 1, 1.5, 2), yticks=(0, 1, 2, 3, 4, 5, 6))
    f.curve(lambda x: 1 + 3 * (x - 1), color="green", width=1.8)
    f.curve(lambda x: 1 + 3 * (x - 1) + 3 * (x - 1) ** 2, color="purple", width=1.8, dashed=True)
    f.curve(lambda x: x ** 3, color="blue", width=2.2)
    f.point((1, 1), r=4)
    f.label((1.75, 1.75 ** 3), "x^3", "blue", offset=(-14, -8), anchor="end")
    f.note((0.55, -0.35), w["line"], "green", offset=(10, 8), anchor="start")
    f.note((0.2, 1 - 2.4 + 1.92), w["parabola"], "purple", offset=(6, -12), anchor="start")
    return {"near": f}

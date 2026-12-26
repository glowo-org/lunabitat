"""differentiation-rules: the slope of a formula from the slopes of its parts: powers, sums, products, a function inside a function, quotients."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Differentiation rules", "vi": "Quy tắc đạo hàm (differentiation rules)"}
ALSO = ["rules of differentiation", "derivative rules", "power rule", "product rule", "quotient rule", "sum rule",
        "constant factor rule", "chain rule in one variable", "function inside a function", "composite function"]

TEXT = {
    "en": r"""The **differentiation rules** give the [derivative](concept:derivative-as-slope) of a formula from the derivatives of its parts. $u$ and $v$ are functions of $x$, and $c$ is a number.

- **Power**, for every $n$: $(x^n)' = n\,x^{n-1}$. So $\frac{1}{x} = x^{-1}$ has the slope $-\frac{1}{x^2}$, and $\sqrt{x} = x^{1/2}$ has $\frac{1}{2\sqrt{x}}$. A constant has slope 0.
- **Sum, constant factor**: $(u + v)' = u' + v'$ and $(c\,u)' = c\,u'$.
- **Product**: $(u\,v)' = u'v + u\,v'$.
- **Chain**, for a function inside a function: $\big(f(g(x))\big)' = f'(g(x)) \cdot g'(x)$. The outer slope, at the inner value, times the inner slope.
- **Quotient**, the product $u \cdot v^{-1}$ with the chain rule:

$$
\left(\frac{u}{v}\right)' = \frac{u'v - u\,v'}{v^2}
$$

For example, $y = (x^2 + 1)^3$ at $x = 1$. Inside, $u = x^2 + 1 = 2$ has the slope $2x = 2$. Outside, $u^3$ has the slope $3u^2 = 12$. So $y' = 12 \cdot 2 = 24$.

![A small change of $x$ becomes 2 times as large in $u$, and that becomes 12 times as large in $y$ (rounded).](figure:chain)

If $x$ acts by several paths, [the paths add up](concept:multivariable-chain-rule).

**The trap.** The slope of a product is not the product of the slopes: $x \cdot x$ has $2x$, not $1 \cdot 1$.""",
    "vi": r"""**Các quy tắc đạo hàm (differentiation rules)** cho [đạo hàm](concept:derivative-as-slope) của một công thức từ đạo hàm của các phần tạo nên nó. $u$ và $v$ là các hàm số của $x$, còn $c$ là một con số.

- **Luỹ thừa**, với mọi $n$: $(x^n)' = n\,x^{n-1}$. Vậy $\frac{1}{x} = x^{-1}$ có độ dốc $-\frac{1}{x^2}$, và $\sqrt{x} = x^{1/2}$ có độ dốc $\frac{1}{2\sqrt{x}}$. Hằng số có độ dốc 0.
- **Tổng, và nhân với một số**: $(u + v)' = u' + v'$ và $(c\,u)' = c\,u'$.
- **Quy tắc tích**: $(u\,v)' = u'v + u\,v'$.
- **Quy tắc chuỗi (chain rule)**, khi một hàm nằm trong một hàm khác: $\big(f(g(x))\big)' = {f'(g(x)) \cdot g'(x)}$. Lấy độ dốc của hàm ngoài, tại giá trị của hàm trong, nhân với độ dốc của hàm trong.
- **Quy tắc thương**, tức là tích $u \cdot v^{-1}$ kết hợp với quy tắc chuỗi:

$$
\left(\frac{u}{v}\right)' = \frac{u'v - u\,v'}{v^2}
$$

Ví dụ, $y = (x^2 + 1)^3$ tại $x = 1$. Bên trong, $u = x^2 + 1 = 2$ có độ dốc $2x = 2$. Bên ngoài, $u^3$ có độ dốc $3u^2 = 12$. Vậy $y' = 12 \cdot 2 = 24$.

![Một thay đổi nhỏ của $x$ được nhân với 2 khi sang $u$, rồi nhân với 12 khi sang $y$ (đã làm tròn).](figure:chain)

Nếu $x$ ảnh hưởng đến kết quả qua nhiều con đường, [hãy cộng các đường lại](concept:multivariable-chain-rule).

**Chỗ dễ sai.** Độ dốc của một tích không phải là tích của các độ dốc: $x \cdot x$ có độ dốc $2x$, không phải $1 \cdot 1$.""",
}

X, NUDGE = 1, 0.01


def figures(p, lang):
    """y = (x^2 + 1)^3 as two steps: the values in boxes, the slopes on the arrows, and a nudge that travels along."""
    u = X * X + 1
    inner, outer = 2 * X, 3 * u * u
    f = canvas(360, 112)
    boxes = [(36, 60, "x", X, NUDGE), (174, 88, "u = x^2 + 1", u, NUDGE * inner), (318, 72, "y = u^3", u ** 3, NUDGE * inner * outer)]
    top, base = 14, 64
    for x, wide, name, value, change in boxes:
        f.polygon([(x - wide / 2, top), (x + wide / 2, top), (x + wide / 2, base), (x - wide / 2, base)], "gray", opacity=0.08, width=1)
        f.label((x, top + 15), name)
        f.label((x, top + 36), str(value))
        f.label((x, base + 26), f"+{change:g}", "orange")
    for (x0, w0, *_), (x1, w1, *_), slope in zip(boxes, boxes[1:], (inner, outer)):
        a, b, y = x0 + w0 / 2 + 3, x1 - w1 / 2 - 3, (top + base) / 2
        f.arrow((a, y), (b, y), "gray", width=1.4)
        f.label(((a + b) / 2, y), f"\\times {slope}", "green", offset=(0, -14))
        f.arrow((x0 + 26, base + 26), (x1 - 26, base + 26), "orange", width=1.2)
    return {"chain": f}

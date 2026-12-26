"""multivariable-chain-rule: how a change travels back through a computation: along each path a product, over the paths a sum."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Multivariable chain rule", "vi": "Quy tắc chuỗi nhiều biến (multivariable chain rule)"}
ALSO = ["chain rule", "total derivative", "sum over paths", "chain rule for partial derivatives"]

TEXT = {
    "en": r"""The **multivariable chain rule** says how fast a result $L$ changes with a value $x$ that reaches it by several paths: multiply the derivatives along each path, then add up the paths.

$$
\frac{\partial L}{\partial x} = \sum_i \frac{\partial L}{\partial u_i} \cdot \frac{\partial u_i}{\partial x}
$$

Each $u_i$ is computed directly from $x$.

To get the derivative with respect to every value at once, start with 1 at $L$ and walk back. Each step receives a number $g$ and passes back:

- **a product** $u \cdot v$: $g \cdot v$ to $u$, and $g \cdot u$ to $v$;
- **a sum**: $g$ to each term;
- **a function** $f(u)$: $g \cdot f'(u)$ to $u$.

A value used in several places **adds up** all it receives.

![Black: the values, from left to right. Orange: what comes back, from right to left.](figure:back)

Here $x$ gets $15$ through $a$ and $10$ through $b$, so $\partial L / \partial x = 25$: raise $x$ by $0.01$, and $L$ grows by about $0.25$.

**The trap.** Do not keep only the last share: add it to those before.""",
    "vi": r"""**Quy tắc chuỗi nhiều biến (multivariable chain rule)** cho biết kết quả $L$ thay đổi nhanh thế nào theo một giá trị $x$, khi $x$ ảnh hưởng đến $L$ qua nhiều con đường: nhân các đạo hàm dọc theo từng đường, rồi cộng các đường lại.

$$
\frac{\partial L}{\partial x} = \sum_i \frac{\partial L}{\partial u_i} \cdot \frac{\partial u_i}{\partial x}
$$

Mỗi $u_i$ là một giá trị được tính trực tiếp từ $x$.

Để có đạo hàm theo mọi giá trị chỉ trong một lượt, bắt đầu với số 1 tại $L$ rồi đi ngược về. Mỗi phép tính nhận một số $g$ và gửi ngược lại:

- **phép nhân** $u \cdot v$: gửi $g \cdot v$ cho $u$, và $g \cdot u$ cho $v$;
- **phép cộng**: gửi $g$ cho từng số hạng;
- **hàm** $f(u)$: gửi $g \cdot f'(u)$ cho $u$.

Giá trị nào được dùng ở nhiều nơi thì **cộng dồn** mọi phần nó nhận được.

![Đen: các giá trị, tính từ trái sang phải. Cam: những gì được gửi ngược lại, từ phải sang trái.](figure:back)

Ở đây $x$ nhận $15$ qua $a$ và $10$ qua $b$, nên $\partial L / \partial x = 25$: tăng $x$ thêm $0.01$ thì $L$ tăng khoảng $0.25$.

**Chỗ dễ sai.** Đừng chỉ giữ phần nhận được sau cùng: hãy cộng nó vào các phần trước.""",
}

X, Y = 2, 5


def figures(p, lang):
    """L = a b with a = x y and b = x + 1: the values in boxes, and on each arrow the share that comes back."""
    a, b = X * Y, X + 1
    f = canvas(352, 214)
    boxes = {"y": (30, 38, 48, 30, f"y = {Y}"), "x": (30, 126, 48, 30, f"x = {X}"), "a": (194, 38, 72, 46, "a = x · y", a),
             "b": (194, 174, 72, 46, "b = x + 1", b), "L": (308, 106, 72, 46, "L = a · b", a * b)}
    for x, y, wide, tall, text, *value in boxes.values():
        f.polygon([(x - wide / 2, y - tall / 2), (x + wide / 2, y - tall / 2), (x + wide / 2, y + tall / 2),
                   (x - wide / 2, y + tall / 2)], "gray", opacity=0.08, width=1)
        f.label((x, y), text, offset=(0, -10 if value else 0))
        if value:
            f.label((x, y), str(value[0]), offset=(0, 10))
    edge = lambda name, sign, up=0: (boxes[name][0] + sign * boxes[name][2] / 2, boxes[name][1] + up)
    for u, v, up in (("y", "a", 0), ("x", "a", 14), ("x", "b", 0), ("a", "L", -10), ("b", "L", 10)):
        f.arrow(edge(u, 1), edge(v, -1, up), "gray", width=1.4)
    f.label((106, 24), f"{b} · {X} = {b * X}", "orange")
    f.label((66, 80), f"{b} · {Y} = {b * Y}", "orange")
    f.label((114, 138), str(a), "orange")
    f.label((264, 60), str(b), "orange")
    f.label((264, 152), str(a), "orange")
    f.label((6, 156), f"{b * Y} + {a} = {b * Y + a}", "orange", anchor="start")
    return {"back": f}

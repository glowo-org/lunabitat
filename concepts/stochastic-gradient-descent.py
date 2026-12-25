"""stochastic-gradient-descent: many small steps against the gradient of a random batch, and what the learning rate does."""
import random

from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Stochastic gradient descent", "vi": "Hạ gradient ngẫu nhiên (stochastic gradient descent, SGD)"}
ALSO = ["SGD", "mini-batch", "minibatch", "mini-batch gradient descent", "learning rate", "step size", "epoch", "batch size"]

TEXT = {
    "en": r"""**Stochastic gradient descent (SGD)** trains a model in many small steps: each moves the weights a little against the gradient of the loss, computed on a small random **batch** of the examples.

$$
w \leftarrow w - \eta \cdot \nabla L_\text{batch}(w)
$$

$L_\text{batch}$ is the mean loss of the batch, $\eta$ the **learning rate**. The gradient of a batch is a noisy estimate of the one over all examples, but far cheaper, so you can take many more steps.

An **epoch** is one pass over all examples, in a new random order: 1000 examples in batches of 20 make 50 steps.

![One weight during training. Dashed: its best value.](figure:rates)

- **Rate too small**: the loss falls, but very slowly.
- **Too large**: steps jump past the best value. The loss swings, or grows until it is `nan`.

**Why the rate often shrinks towards the end**: at a constant rate, the noise of the batches keeps the weights moving around the best values. Smaller steps let them settle.""",
    "vi": r"""**Hạ gradient ngẫu nhiên (stochastic gradient descent, SGD)** huấn luyện mô hình bằng nhiều bước nhỏ: mỗi bước dịch các trọng số một chút ngược hướng gradient của hàm mất mát (loss), tính trên một **lô (batch)** nhỏ gồm các mẫu lấy ngẫu nhiên.

$$
w \leftarrow w - \eta \cdot \nabla L_\text{batch}(w)
$$

$L_\text{batch}$ là mất mát trung bình của lô, $\eta$ là **tốc độ học (learning rate)**. Gradient của một lô chỉ là ước lượng có nhiễu của gradient trên toàn bộ các mẫu, nhưng rẻ hơn nhiều, nên bạn đi được nhiều bước hơn hẳn.

Một **epoch** là một lượt đi qua toàn bộ các mẫu, theo một thứ tự ngẫu nhiên mới: 1000 mẫu chia thành các lô 20 mẫu là 50 bước.

![Một trọng số trong lúc huấn luyện. Nét đứt: giá trị tốt nhất của nó.](figure:rates)

- **Tốc độ học quá nhỏ**: mất mát có giảm, nhưng rất chậm.
- **Quá lớn**: các bước nhảy vọt qua giá trị tốt nhất. Mất mát dao động, hoặc tăng mãi cho đến khi thành `nan`.

**Vì sao tốc độ học thường giảm dần về cuối**: nếu nó không đổi, nhiễu của các lô khiến các trọng số cứ dao động quanh giá trị tốt nhất. Bước nhỏ dần thì chúng mới ổn định lại.""",
}

WORDS = {
    "en": {"first": "the first steps", "last": "the last steps, enlarged", "small": "too small", "right": "good", "large": "too large",
           "constant": "constant rate", "shrinks": "shrinking rate"},
    "vi": {"first": "các bước đầu", "last": "các bước cuối, phóng to", "small": "quá nhỏ", "right": "vừa", "large": "quá lớn",
           "constant": "tốc độ không đổi", "shrinks": "tốc độ giảm dần"},
}

BEST, STEPS, SEED = 1.0, 60, 9  # a seed whose run shows both ends clearly


def run(rate, steps):
    """The weight after each step, fitted to y = w x on batches of 4 noisy examples, x = 1 or -1; `rate(k)` for step k."""
    rng, w, out = random.Random(SEED), 0.0, [0.0]
    for k in range(steps):
        batch = [(x, BEST * x + rng.gauss(0, 0.25)) for x in (rng.choice((-1, 1)) for _ in range(4))]
        w -= rate(k) * sum(2 * (w * x - y) * x for x, y in batch) / len(batch)
        out.append(w)
    return out


def figures(p, lang):
    """One weight over the steps: at the start for three rates; at the end for a constant and a shrinking one."""
    words = WORDS[lang]
    f = canvas(360, 212)
    wide, top, base = 160, 30, 200
    middle = (top + base) / 2

    def panel(left, title, first, last, high, paths):
        at = lambda k, w: (left + (k - first) * wide / (last - first), middle - (w - BEST) * high)
        f.polygon([(left, top), (left + wide, top), (left + wide, base), (left, base)], "gray", opacity=0.05, stroke=False)
        f.note((left + wide / 2, top - 14), words[title], "ink")
        f.segment((left, middle), (left + wide, middle), "gray", width=1.2, dashed=True)
        for path, color in paths:
            for k in range(first, last):
                a, b = at(k, path[k]), at(k + 1, path[k + 1])
                if not (top <= a[1] <= base):
                    break
                if not (top <= b[1] <= base):  # it leaves the panel: up to the edge
                    edge = top if b[1] < top else base
                    b = (a[0] + (b[0] - a[0]) * (edge - a[1]) / (b[1] - a[1]), edge)
                    f.segment(a, b, color, width=1.8)
                    break
                f.segment(a, b, color, width=1.8)

    small, right, large = (run(lambda k, r=r: r, STEPS) for r in (0.012, 0.2, 1.05))
    shrinks = run(lambda k: 0.2 * min(1, (STEPS - k) / 30), STEPS)
    panel(8, "first", 0, 20, 32, [(small, "gray"), (large, "red"), (right, "blue")])
    panel(192, "last", 30, STEPS, 300, [(right, "blue"), (shrinks, "green")])
    f.note((162, top + 10), words["large"], "red", anchor="end")
    f.note((162, middle + 38), words["small"], "gray", anchor="end")
    f.note((162, middle - 12), words["right"], "blue", anchor="end")
    f.note((198, top + 10), words["constant"], "blue", anchor="start")
    f.note((198, base - 10), words["shrinks"], "green", anchor="start")
    return {"rates": f}

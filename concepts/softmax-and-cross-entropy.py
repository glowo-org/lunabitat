"""softmax-and-cross-entropy: scores into probabilities, the loss of the true class, and why a shift of all scores is free."""
import math

from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Softmax and cross-entropy", "vi": "Softmax và cross-entropy"}
ALSO = ["softmax", "cross-entropy", "cross-entropy loss", "negative log-likelihood", "log loss", "logits", "softmax loss"]

TEXT = {
    "en": r"""**Softmax** turns a list of scores, such as one per class, into probabilities, all above 0 and adding up to 1. **Cross-entropy** is the loss of one example: minus the natural logarithm of the probability of its true class.

$$
p_k = \frac{e^{z_k}}{\sum_j e^{z_j}} \qquad \text{loss} = -\log p_y
$$

Here $z_k$ is the score (logit) of class $k$, and $y$ is the true class.

![Three classes with scores 1, 3 and 0. Right: the loss, if that class is the true one.](figure:loss)

The loss is near 0 when the true class gets almost all the probability, and grows without limit as that probability goes to 0. Equal scores for $K$ classes give $\log K$, about 2.3 for ten. The loss of many examples is their mean.

**Adding one number to all scores changes nothing**: every $e^{z_k}$ is multiplied by the same factor, which cancels.

**The trap.** $e^{z}$ overflows: in `float64` from $z = 710$ on, in `float32` from 89. So subtract the largest score from all of them first. Then no exponent is above 0.""",
    "vi": r"""**Softmax** biến một danh sách điểm số, chẳng hạn mỗi lớp một điểm, thành các xác suất: số nào cũng lớn hơn 0, và tổng bằng 1. **Cross-entropy** là giá trị mất mát (loss) của một mẫu: lấy logarit tự nhiên của xác suất mà lớp đúng nhận được, rồi đổi dấu.

$$
p_k = \frac{e^{z_k}}{\sum_j e^{z_j}} \qquad \text{loss} = -\log p_y
$$

Ở đây $z_k$ là điểm số (logit) của lớp $k$, còn $y$ là lớp đúng.

![Ba lớp có điểm số 1, 3 và 0. Bên phải: giá trị mất mát nếu lớp đó là lớp đúng.](figure:loss)

Giá trị mất mát gần 0 khi lớp đúng nhận gần hết xác suất, và tăng không giới hạn khi xác suất đó tiến về 0. Nếu $K$ lớp có điểm số bằng nhau, mất mát là $\log K$, khoảng 2.3 với mười lớp. Với nhiều mẫu thì lấy trung bình.

**Cộng cùng một số vào mọi điểm số thì kết quả không đổi**: mọi $e^{z_k}$ được nhân với cùng một thừa số, và thừa số đó bị triệt tiêu.

**Chỗ dễ sai.** $e^{z}$ bị tràn số (overflow) từ $z = 710$ với `float64`, và từ 89 với `float32`. Vì vậy, trước hết hãy trừ mọi điểm số cho điểm lớn nhất. Khi đó không số mũ nào lớn hơn 0.""",
}

WORDS = {
    "en": {"loss": "loss", "p": "probability of the true class"},
    "vi": {"loss": "mất mát", "p": "xác suất của lớp đúng"},
}

SCORES, COLORS = [1, 3, 0], ["orange", "blue", "purple"]


def figures(p, lang):
    """The scores, their exponentials and the probabilities in a table; the curve -log p with the three on it."""
    w = WORDS[lang]
    exps = [math.exp(z) for z in SCORES]
    probs = [e / sum(exps) for e in exps]
    f = canvas(360, 206)
    cell, top = (44, 34), 52
    f.matrix([[str(z), f"{e:.1f}", f"{q:.3f}"] for z, e, q in zip(SCORES, exps, probs)], at=(10, top), cell=cell,
             heads=["z", "e^z", "p"], colors={(i, 2): c for i, c in enumerate(COLORS)}, brackets=False)
    f.note((10 + 1.5 * cell[0], top + 3 * cell[1] + 14), f"{sum(exps):.1f}", "gray")
    f.note((10 + 2.5 * cell[0], top + 3 * cell[1] + 14), "1", "gray")
    f.note((10 + 0.5 * cell[0], top + 3 * cell[1] + 14), "$\\Sigma$", "gray")
    left, base, wide, high = 184, 166, 158, 38
    at = lambda q, loss: (left + q * wide, base - loss * high)
    f.segment((left, base), at(1.04, 0), "gray", width=1.2)
    f.segment((left, base), at(0, 3.9), "gray", width=1.2)
    f.note(at(0, 3.9), w["loss"], "ink", offset=(0, -10))
    f.note(at(0.5, 0), w["p"], "ink", offset=(0, 30))
    for q in (0, 0.5, 1):
        f.note(at(q, 0), f"{q:g}", offset=(0, 13))
    qs = [math.exp(-3.8 + 3.8 * k / 60) for k in range(61)]
    for a, b in zip(qs, qs[1:]):
        f.segment(at(a, -math.log(a)), at(b, -math.log(b)), "gray", width=1.8)
    for q, c in zip(probs, COLORS):
        spot = at(q, -math.log(q))
        f.point(spot, color=c, r=4.4)
        f.note(spot, f"{-math.log(q):.2f}", c, offset=(8, -8), anchor="start") if q < 0.5 else f.note(spot, f"{-math.log(q):.2f}", c, offset=(0, -14))
    return {"loss": f}

"""overfitting: a model that fits its training examples so closely that it gets worse on new ones, and how that shows."""
from draw import Graph

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Overfitting", "vi": "Quá khớp (overfitting)"}
ALSO = ["overfit", "over-fitting", "memorization", "memorize", "memorise", "memorizing the training set", "memorising the training set",
        "poor generalization"]

TEXT = {
    "en": r"""A model is **overfitting** when it fits its training examples so closely that it gets worse on new ones. It has learnt their chance details, such as noise, and not only the rule behind them.

![Both were fitted to the six filled points. The curve goes through all of them, the line through none. The hollow points are new; dashed is how far the curve misses them.](figure:fits)

The mean squared errors:

$$
\begin{array}{r|cc} & \text{training points} & \text{new points} \\ \hline \text{line} & 0.12 & 0.13 \\ \text{curve} & 0 & 0.97 \end{array}
$$

**How to see it.** Keep some examples apart, and never train on them: the **held-out** or **validation** examples. As training goes on, the loss on the training examples keeps falling, while the loss on the held-out ones stops falling and climbs. Accuracy shows it too: near 100% on the training examples, far less on the others. If both losses stay high, the model has learnt too little (**underfitting**).

**What helps**: more examples, or changed copies of those you have, a smaller model, or a penalty on large weights.

**The trap.** The training loss alone does not warn you: it looks best when the model has learnt its examples by heart.""",
    "vi": r"""Mô hình bị **quá khớp (overfitting)** khi nó khớp với các mẫu huấn luyện sát đến mức lại kém đi trên mẫu mới. Nó đã học cả những chi tiết ngẫu nhiên của chúng, chẳng hạn nhiễu, chứ không chỉ quy luật đằng sau.

![Cả hai đường đều được khớp với sáu điểm đặc. Đường cong đi qua tất cả, đường thẳng không đi qua điểm nào. Các điểm rỗng là điểm mới; nét đứt cho thấy đường cong lệch khỏi chúng bao xa.](figure:fits)

Trung bình của bình phương sai số (mean squared error):

$$
\begin{array}{r|cc} & \text{điểm huấn luyện} & \text{điểm mới} \\ \hline \text{đường thẳng} & 0.12 & 0.13 \\ \text{đường cong} & 0 & 0.97 \end{array}
$$

**Cách nhận ra.** Để riêng ra một số mẫu và không bao giờ huấn luyện trên chúng: đó là các mẫu **kiểm định (validation, held-out)**. Càng huấn luyện, mất mát (loss) trên các mẫu huấn luyện càng giảm, còn mất mát trên các mẫu kiểm định thôi giảm rồi tăng. Độ chính xác cũng cho thấy điều đó: gần 100% trên các mẫu huấn luyện, thấp hơn nhiều trên các mẫu kia. Nếu cả hai mất mát đều cao thì mô hình học chưa đủ (**underfitting**).

**Cách khắc phục**: thêm mẫu, hoặc biến đổi những mẫu đang có để có mẫu mới, dùng mô hình nhỏ hơn, hoặc phạt các trọng số lớn.

**Chỗ dễ sai.** Chỉ nhìn mất mát trên các mẫu huấn luyện thì không thấy dấu hiệu nào: nó đẹp nhất đúng lúc mô hình đã học thuộc lòng các mẫu.""",
}

WORDS = {
    "en": {"line": "line", "curve": "curve"},
    "vi": {"line": "đường thẳng", "curve": "đường cong"},
}

#: The training points, the new ones, and the line of least squares through the first: y = 1 + x / 2.
TRAIN = [(0, 1.2), (1, 1.0), (2, 2.4), (3, 2.2), (4, 3.4), (5, 3.3)]
NEW = [(0.5, 1.6), (1.5, 1.4), (2.5, 2.0), (3.5, 3.2), (4.5, 2.9)]


def line(x):
    return 1 + x / 2


def curve(x):
    """The polynomial of degree 5 through all six training points (Lagrange)."""
    total = 0
    for i, (a, y) in enumerate(TRAIN):
        for j, (b, _) in enumerate(TRAIN):
            if i != j:
                y *= (x - b) / (a - b)
        total += y
    return total


def error(f, points):
    return sum((f(x) - y) ** 2 for x, y in points) / len(points)


#: The table of the text.
assert [f"{error(f, q):.2f}" for f in (line, curve) for q in (TRAIN, NEW)] == ["0.12", "0.13", "0.00", "0.97"]


def figures(p, lang):
    """Six training points, a line near them and a curve through them, and five new points that only the line is near."""
    w = WORDS[lang]
    f = Graph((-0.2, 5.2), (0, 4.5), (326, 210), names=("$x$", "$y$"))
    f.curve(line, 0, 5, "green", width=2)
    f.curve(curve, 0, 5, "orange", width=2)
    for x, y in NEW:
        f.segment((x, y), (x, curve(x)), "orange", width=1.2, dashed=True)
        f.point((x, y), color="ink", r=4, hollow=True)
    for q in TRAIN:
        f.point(q, color="ink", r=4)
    f.note((4.62, curve(4.62)), w["curve"], "orange", offset=(-8, -10), anchor="end")
    f.note((3.2, line(3.2)), w["line"], "green", offset=(-2, -14), anchor="end")
    return {"fits": f}

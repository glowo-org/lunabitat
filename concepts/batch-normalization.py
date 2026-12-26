"""batch-normalization: each channel brought to mean 0 and variance 1 over the batch, then a learned scale and shift; stored statistics once trained."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Batch normalisation", "vi": "Chuẩn hoá theo lô (batch normalisation)"}
ALSO = ["batch norm", "batchnorm", "BN", "BatchNorm2d", "nn.BatchNorm2d", "running mean and variance"]

TEXT = {
    "en": r"""**Batch normalisation** is a layer that brings each channel to mean 0 and variance 1 over the batch, then gives it a learned scale and shift. It often stands between a convolution and its ReLU.

Take all numbers of one channel, over all pictures and positions. With their mean $\mu$ and [variance](concept:variance) $\sigma^2$:

$$
\hat{x} = \frac{x - \mu}{\sqrt{\sigma^2 + \varepsilon}} \qquad y = \gamma\,\hat{x} + \beta
$$

$\gamma$ and $\beta$ are learned, one pair per channel. A tiny $\varepsilon$ prevents a division by 0.

![Channel 1 has $\mu = 4$ and $\sigma = 2$, so the 7 becomes $(7 - 4)/2 = 1.5$. With $\gamma = 4$ and $\beta = -1$, it leaves as $y = 5$.](figure:channel)

**What it is for.** Every convolution changes the scale of the signal, and over many of them the changes multiply. This layer keeps the scale steady, so deep networks train.

**Once trained**, the layer uses its **running mean** and **running variance** instead, averages stored during training. The output for a picture then no longer depends on the rest of its batch.

**The trap.** If you forget `model.eval()` in PyTorch, the output still depends on the batch.""",
    "vi": r"""**Chuẩn hoá theo lô (batch normalisation)** là một lớp đưa mỗi kênh về trung bình 0 và phương sai 1, tính trên cả lô (batch), rồi nhân với một hệ số và cộng một độ dịch, cả hai đều được học. Nó thường đứng giữa một phép tích chập và ReLU.

Lấy mọi số của một kênh, trong tất cả các ảnh và ở mọi vị trí. Với trung bình $\mu$ và [phương sai](concept:variance) $\sigma^2$ của chúng:

$$
\hat{x} = \frac{x - \mu}{\sqrt{\sigma^2 + \varepsilon}} \qquad y = \gamma\,\hat{x} + \beta
$$

$\gamma$ và $\beta$ được học, mỗi kênh một cặp. $\varepsilon$ rất nhỏ, chỉ để tránh chia cho 0.

![Kênh 1 có $\mu = 4$ và $\sigma = 2$, nên số 7 trở thành $(7 - 4)/2 = 1.5$. Với $\gamma = 4$ và $\beta = -1$, nó đi ra là $y = 5$.](figure:channel)

**Để làm gì.** Mỗi phép tích chập làm thay đổi độ lớn của tín hiệu, và qua nhiều phép, các thay đổi đó nhân lên. Lớp này giữ cho độ lớn ổn định, nhờ vậy mạng sâu học được.

**Khi đã huấn luyện xong**, lớp này dùng **trung bình động (running mean)** và **phương sai động (running variance)** của nó, tức là các giá trị trung bình đã lưu trong lúc huấn luyện. Khi đó đầu ra của một ảnh không còn phụ thuộc vào các ảnh khác trong lô.

**Chỗ dễ sai.** Trong PyTorch, nếu quên gọi `model.eval()` thì đầu ra vẫn phụ thuộc vào lô.""",
}

WORDS = {
    "en": {"picture": "picture {n}", "channel": "channel {n}", "mean": "mean 4", "std": ["standard", "deviation 2"],
           "own": ["a mean and", "deviation", "of its own"], "after": r"$\hat{x}$"},
    "vi": {"picture": "ảnh {n}", "channel": "kênh {n}", "mean": "trung bình 4", "std": ["độ lệch", "chuẩn 2"],
           "own": ["trung bình và", "độ lệch chuẩn", "riêng"], "after": r"$\hat{x}$"},
}

#: Two channels in a batch of two pictures: a 2 x 2 map for each.
FIRST = [[[1, 5], [4, 7]], [[2, 2], [6, 5]]]
SECOND = [[[40, 10], [90, 60]], [[20, 70], [30, 80]]]


def figures(p, lang):
    """The numbers that share one mean and one deviation: channel 1 in both pictures; and what they become."""
    w = WORDS[lang]
    numbers = [v for m in FIRST for r in m for v in r]
    mean = sum(numbers) / 8
    std = (sum((v - mean) ** 2 for v in numbers) / 8) ** 0.5
    assert (mean, std) == (4, 2)
    cell, left, gap, top, step = 36, 66, 26, 34, 100
    size = 2 * cell
    right = left + 2 * size + gap
    f = canvas(right + 104, top + 2 * step + size + 12)
    at = lambda n, row: (left + n * (size + gap), top + row * step)
    normal = [[[f"{(v - mean) / std:g}".replace("-", "−") for v in r] for r in m] for m in FIRST]
    for n in range(2):
        f.note((at(n, 0)[0] + size / 2, 12), w["picture"].format(n=n + 1), "ink")
        f.matrix(FIRST[n], at=at(n, 0), cell=cell, brackets=False)
        f.matrix(normal[n], at=at(n, 1), cell=cell, brackets=False)
        f.matrix(SECOND[n], at=at(n, 2), cell=cell, brackets=False, dim=[(i, j) for i in range(2) for j in range(2)])
    for row, color in ((0, "blue"), (1, "green"), (2, "gray")):
        x, y = left - 7, top + row * step - 7
        box = [(x, y), (right + 7, y), (right + 7, y + size + 14), (x, y + size + 14)]
        f.polygon(box, color, opacity=0.08 if row < 2 else 0, width=1.4, dashed=row == 2)
    middle = lambda row: top + row * step + size / 2
    f.note((left - 14, middle(0)), w["channel"].format(n=1), "blue", anchor="end")
    f.note((left - 14, middle(1)), w["after"], "green", anchor="end")
    f.note((left - 14, middle(2)), w["channel"].format(n=2), "gray", anchor="end")
    for k, text in enumerate([w["mean"], *w["std"]]):
        f.note((right + 15, middle(0) + 16 * (k - 1)), text, "blue", anchor="start")
    for k, text in enumerate(w["own"]):
        f.note((right + 15, middle(2) + 16 * (k - 1)), text, "gray", anchor="start")
    f.arrow((right + 40, middle(0) + 34), (right + 40, middle(1) + 4), "green", width=1.6)
    return {"channel": f}

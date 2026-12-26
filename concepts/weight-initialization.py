"""weight-initialization: random first weights, of the size that hands the signal on with its spread kept."""
import math

from draw import Graph

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Weight initialisation", "vi": "Khởi tạo trọng số (weight initialisation)"}
ALSO = ["initialization", "initialisation", "initial weights", "Xavier initialization", "Glorot initialization",
        "He initialization", "Kaiming initialization", "Xavier initialisation", "Glorot initialisation",
        "He initialisation", "Kaiming initialisation", "fan-in"]

TEXT = {
    "en": r"""**Weight initialisation** chooses the first weights of a network: random, around 0, of a size that keeps the signal's spread from layer to layer. (Units with equal weights would all learn the same.)

A unit adds up $n$ inputs, each times a weight, so its output has about $n \cdot \mathrm{Var}(w)$ times their [variance](concept:variance). The spread stays the same with

- $\mathrm{Var}(w) = \frac{1}{n}$: **Xavier** or **Glorot** (often with $n$ averaged over inputs and outputs);
- $\mathrm{Var}(w) = \frac{2}{n}$ before a ReLU, which sets about half of the values to 0: **He** or **Kaiming**.

For a convolution, $n$ is kernel height × width × input channels.

Without ReLU, $n = 100$ needs the standard deviation $\sqrt{1/100} = 0.1$. With 0.05, each layer multiplies the variance by $100 \cdot 0.05^2 = \frac14$, the spread by $\frac12$:

![The spread of the signal after each layer, for three standard deviations of the weights. Each step upwards is a factor of 10.](figure:spread)

The gradient dies or blows up in the same way.

**The trap.** $\frac1n$ and $\frac2n$ are variances. Random generators usually take the standard deviation.""",
    "vi": r"""**Khởi tạo trọng số (weight initialisation)** là chọn các trọng số ban đầu của mạng: ngẫu nhiên, quanh 0, với độ lớn sao cho tín hiệu giữ được độ phân tán từ lớp này sang lớp khác. (Các nơ-ron có trọng số bằng nhau thì sẽ học giống hệt nhau.)

Một nơ-ron cộng $n$ đầu vào, mỗi đầu vào nhân với một trọng số, nên [phương sai](concept:variance) của đầu ra bằng khoảng $n \cdot \mathrm{Var}(w)$ lần phương sai của đầu vào. Độ phân tán giữ nguyên với

- $\mathrm{Var}(w) = \frac{1}{n}$: **Xavier** hay **Glorot** (thường lấy $n$ là trung bình của số đầu vào và số đầu ra);
- $\mathrm{Var}(w) = \frac{2}{n}$ khi theo sau là ReLU, vì ReLU đưa khoảng một nửa các giá trị về 0: **He** hay **Kaiming**.

Với phép tích chập, $n$ là chiều cao × chiều rộng của kernel × số kênh vào.

Khi không có ReLU, $n = 100$ cần độ lệch chuẩn $\sqrt{1/100} = 0.1$. Với 0.05, mỗi lớp nhân phương sai với $100 \cdot 0.05^2 = \frac14$, tức là nhân độ phân tán với $\frac12$:

![Độ phân tán của tín hiệu sau mỗi lớp, với ba độ lệch chuẩn của trọng số. Mỗi nấc đi lên là gấp 10 lần.](figure:spread)

Gradient cũng tắt dần hoặc bùng nổ như vậy.

**Chỗ dễ sai.** $\frac1n$ và $\frac2n$ là phương sai. Các hàm sinh số ngẫu nhiên thường nhận độ lệch chuẩn.""",
}

WORDS = {
    "en": {"layer": "layer", "spread": "spread", "blows": "0.2: blows up", "keeps": "0.1: keeps its spread", "dies": "0.05: dies"},
    "vi": {"layer": "lớp", "spread": "độ phân tán", "blows": "0.2: bùng nổ", "keeps": "0.1: giữ nguyên độ phân tán", "dies": "0.05: tắt dần"},
}

INPUTS, LAYERS = 100, 10


def figures(p, lang):
    """The spread after each of ten layers with 100 inputs, on a scale of powers of ten: a factor of sqrt(n) std a layer."""
    w = WORDS[lang]
    ticks = [(-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")]
    f = Graph((0, 10), (-3.3, 3.3), (290, 205), names=(w["layer"], w["spread"]), xticks=(0, 2, 4, 6, 8, 10), yticks=ticks)
    for std, color in ((0.2, "purple"), (0.1, "green"), (0.05, "orange")):
        factor = math.sqrt(INPUTS) * std
        points = [(k, k * math.log10(factor)) for k in range(LAYERS + 1)]
        f.segment(points[0], points[-1], color, width=2)
        for q in points[1:]:
            f.point(q, color=color, r=3)
    f.point((0, 0), r=3.6)
    f.note((5, 1.5), w["blows"], "purple", offset=(-10, -12), anchor="end")
    f.note((9.9, 0), w["keeps"], "green", offset=(0, -14), anchor="end")
    f.note((5, -1.5), w["dies"], "orange", offset=(-10, 12), anchor="end")
    return {"spread": f}

"""exponentials-and-sigmoid: e^x, the logarithm that undoes it, and the sigmoid made from it, each with its slope."""
import math

from draw import Graph

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Exponential, logarithm and sigmoid", "vi": "Hàm mũ, logarit và sigmoid"}
ALSO = ["exponential", "exponential function", "logarithm", "natural logarithm", "natural log", "sigmoid", "sigmoid function",
        "logistic function", "expit", "np.exp", "np.log"]

TEXT = {
    "en": r"""The **exponential** $e^x$ is its own slope, the **natural logarithm** $\ln$ undoes it, and the **sigmoid** $\sigma$ uses it to turn any score into a number between 0 and 1, often read as a probability.

**Exponential**, with $e \approx 2.718$. It is always positive, $e^0 = 1$, $e^{a+b} = e^a \cdot e^b$ and $e^{-x} = \frac{1}{e^x}$. Its [derivative](concept:derivative-as-slope) is $e^x$ again. With a factor inside, $e^{kx}$ has the slope $k\,e^{kx}$, by the [chain rule](concept:differentiation-rules).

**Logarithm**, for positive numbers only: $\ln(e^x) = x$ and $e^{\ln a} = a$. It turns products into sums:

$$
\ln(a \cdot b) = \ln a + \ln b \qquad \ln\frac{1}{a} = -\ln a
$$

Its slope is $\frac{1}{x}$. In code and in many papers, `log` means $\ln$.

**Sigmoid**:

$$
\sigma(z) = \frac{1}{1 + e^{-z}} \qquad \sigma'(z) = \sigma(z)\,(1 - \sigma(z))
$$

For example, $\sigma(0) = 0.5$, with the slope $0.5 \cdot 0.5 = 0.25$. And $\sigma(2) \approx 0.881$, with the slope $0.881 \cdot 0.119 \approx 0.105$. The other side mirrors it: $\sigma(-z) = 1 - \sigma(z)$.

![Blue: the sigmoid. Orange: its slope, largest at 0 and almost 0 far away.](figure:sigmoid)

**The trap.** $\ln(a + b)$ is not $\ln a + \ln b$. And on a computer, $e^z$ overflows from $z \approx 710$ on, in `float64`.""",
    "vi": r"""**Hàm mũ (exponential)** $e^x$ có độ dốc bằng chính nó, **logarit tự nhiên (natural logarithm)** $\ln$ là phép ngược của nó, và **hàm sigmoid** $\sigma$ dùng nó để biến một điểm số bất kỳ thành một số giữa 0 và 1, thường được hiểu là một xác suất.

**Hàm mũ**, với $e \approx 2.718$. Nó luôn dương, $e^0 = 1$, $e^{a+b} = e^a \cdot e^b$ và $e^{-x} = \frac{1}{e^x}$. [Đạo hàm](concept:derivative-as-slope) của nó lại là $e^x$. Khi số mũ có một hệ số, $e^{kx}$ có độ dốc $k\,e^{kx}$, theo [quy tắc chuỗi](concept:differentiation-rules).

**Logarit**, chỉ dành cho số dương: $\ln(e^x) = x$ và $e^{\ln a} = a$. Nó biến tích thành tổng:

$$
\ln(a \cdot b) = \ln a + \ln b \qquad \ln\frac{1}{a} = -\ln a
$$

Độ dốc của nó là $\frac{1}{x}$. Trong code và trong nhiều bài báo, `log` nghĩa là $\ln$.

**Sigmoid**:

$$
\sigma(z) = \frac{1}{1 + e^{-z}} \qquad \sigma'(z) = \sigma(z)\,(1 - \sigma(z))
$$

Ví dụ, $\sigma(0) = 0.5$, với độ dốc $0.5 \cdot 0.5 = 0.25$. Còn $\sigma(2) \approx 0.881$, với độ dốc $0.881 \cdot 0.119 \approx 0.105$. Phía số âm thì đối xứng: $\sigma(-z) = 1 - \sigma(z)$.

![Xanh dương: hàm sigmoid. Cam: độ dốc của nó, lớn nhất tại 0 và gần bằng 0 khi ra xa.](figure:sigmoid)

**Chỗ dễ sai.** $\ln(a + b)$ không bằng $\ln a + \ln b$. Và trên máy tính, $e^z$ bị tràn số (overflow) từ $z \approx 710$ với `float64`.""",
}

WORDS = {
    "en": {"score": "score $z$", "slope": "slope"},
    "vi": {"score": "điểm số $z$", "slope": "độ dốc"},
}


def figures(p, lang):
    """The sigmoid and its slope over the same scores, with the two scores of the example marked on both."""
    words = WORDS[lang]
    sigmoid = lambda z: 1 / (1 + math.exp(-z))
    slope = lambda z: sigmoid(z) * (1 - sigmoid(z))
    g = Graph((-6, 6), (0, 1), (310, 170), names=(words["score"], ""), xticks=(-6, -4, -2, 0, 2, 4, 6),
              yticks=((0, "0"), (0.25, "0.25"), (0.5, "0.5"), (1, "1")))
    g.curve(sigmoid, color="blue", width=2.2)
    g.curve(slope, color="orange", width=2.2)
    for z in (0, 2):
        g.point((z, sigmoid(z)), color="blue", r=4)
        g.point((z, slope(z)), color="orange", r=4)
    g.label((2, sigmoid(2)), "0.88", "blue", offset=(6, 15), anchor="start")
    g.label((2, slope(2)), "0.105", "orange", offset=(6, -13), anchor="start")
    g.label((4.6, sigmoid(4.6)), "\\sigma(z)", "blue", offset=(0, 17))
    g.note((4.6, slope(4.6)), words["slope"], "orange", offset=(0, -13))
    return {"sigmoid": g}

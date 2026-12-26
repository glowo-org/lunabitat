"""finite-difference-check: a gradient tested by nudging one number up and down, with a step neither too large nor too small."""
import math

from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Finite-difference check", "vi": "Kiểm tra bằng sai phân hữu hạn (finite-difference check)"}
ALSO = ["gradient check", "gradient checking", "numerical gradient", "finite differences", "numerical differentiation"]

TEXT = {
    "en": r"""A **finite-difference check** tests a gradient without knowing the answer: nudge one number up and down, and compare the slope of the loss with the gradient's entry for that number.

$$
\frac{L(w + \varepsilon) - L(w - \varepsilon)}{2\varepsilon} \approx \frac{\partial L}{\partial w}
$$

Everything else stays fixed. For $L = w^3$ at $w = 2$ the gradient is 12, and $\varepsilon = 0.01$ gives 12.0001. Nudging only upwards gives 12.0601: use both sides.

**The step.** In `float64`, for numbers of size about 1, take $\varepsilon = 10^{-5}$.

![The error for $w^3$ at 2, by step size. Green: $10^{-5}$.](figure:error)

- **Larger**: the loss bends between the two points.
- **Smaller**: the losses share almost all their digits, and [rounding](concept:float-precision) spoils the difference.

**Compare** slope $a$ and entry $b$ **relative to their size**:

$$
\frac{\lvert a - b \rvert}{\max(\lvert a \rvert, \lvert b \rvert)}
$$

Usually, below $10^{-6}$ is fine, above $10^{-3}$ almost surely wrong. If both are nearly 0, look at $\lvert a - b \rvert$ itself.

Each entry costs two evaluations: test a few per array.

**The trap.** Across a kink, like that of $\max(w, 0)$ at 0, the check fails though the gradient is right.""",
    "vi": r"""**Kiểm tra bằng sai phân hữu hạn (finite-difference check)** thử một gradient mà không cần biết đáp án: nhích một số lên và xuống một chút, rồi so độ dốc của hàm mất mát (loss) với phần tử của gradient ứng với số đó.

$$
\frac{L(w + \varepsilon) - L(w - \varepsilon)}{2\varepsilon} \approx \frac{\partial L}{\partial w}
$$

Mọi số khác giữ nguyên. Với $L = w^3$ tại $w = 2$, gradient là 12, và $\varepsilon = 0.01$ cho 12.0001. Nếu chỉ nhích lên thì được 12.0601: hãy dùng cả hai phía.

**Chọn bước.** Với `float64` và các số có độ lớn cỡ 1, lấy $\varepsilon = 10^{-5}$.

![Sai số với $w^3$ tại 2, theo độ dài bước. Xanh lá: $10^{-5}$.](figure:error)

- **Lớn hơn**: hàm mất mát cong đi giữa hai điểm.
- **Nhỏ hơn**: hai giá trị mất mát giống nhau ở gần hết các chữ số, và [sai số làm tròn](concept:float-precision) làm hỏng hiệu của chúng.

**So sánh** độ dốc $a$ với phần tử $b$ **theo độ lớn của chúng**:

$$
\frac{\lvert a - b \rvert}{\max(\lvert a \rvert, \lvert b \rvert)}
$$

Thường thì dưới $10^{-6}$ là ổn, trên $10^{-3}$ thì gần như chắc chắn sai. Nếu cả hai đều gần 0, hãy xem chính $\lvert a - b \rvert$.

Mỗi phần tử tốn hai lần tính hàm: chỉ cần thử vài phần tử của mỗi mảng.

**Chỗ dễ sai.** Ở chỗ gãy khúc, như của $\max(w, 0)$ tại 0, phép kiểm tra báo sai dù gradient đúng.""",
}

WORDS = {
    "en": {"error": "relative error", "step": "step ε", "bend": "bending", "round": "rounding"},
    "vi": {"error": "sai số tương đối", "step": "bước ε", "bend": "độ cong", "round": "làm tròn"},
}

AT, SLOPE = 2.0, 12.0


def error(step):
    """How far the central difference of w^3 is from its derivative, relative to it, in float64."""
    up, down = AT + step, AT - step
    return abs((up * up * up - down * down * down) / (2 * step) - SLOPE) / SLOPE


def figures(p, lang):
    """The error over the step, both on scales of powers of ten: rounding on the left, the bend on the right."""
    words = WORDS[lang]
    left, base, wide, high = 46, 176, 25, 12
    f = canvas(360, 222)
    at = lambda x, y: (left + (x + 13) * wide, base - (y + 13) * high)
    f.segment(at(-13, -13), at(-0.8, -13), "gray", width=1.2)
    f.segment(at(-13, -13), at(-13, -0.4), "gray", width=1.2)
    for x in (-11, -9, -7, -5, -3, -1):
        f.label(at(x, -13), f"10^{{{x}}}", "gray", offset=(0, 14))
    for y in (-12, -8, -4):
        f.label(at(-13, y), f"10^{{{y}}}", "gray", offset=(-6, 0), anchor="end")
    f.note(at(-13, -0.4), words["error"], "ink", offset=(-10, -10), anchor="start")
    f.note(at(-7, -13), words["step"], "ink", offset=(0, 36))
    f.segment(at(-5, -13), at(-5, -2), "green", width=1.2, dashed=True)
    spots = [(-k / 2, math.log10(max(error(10 ** (-k / 2)), 1e-13))) for k in range(2, 26)]
    for a, b in zip(spots, spots[1:]):
        f.segment(at(*a), at(*b), "blue" if b[0] >= -5 else "orange", width=1.6)
    for x, y in spots:
        f.point(at(x, y), color="blue" if x >= -5 else "orange", r=2.8)
    f.note(at(-2.4, -8), words["bend"], "blue", anchor="start")
    f.note(at(-9, -5), words["round"], "orange", offset=(10, -4), anchor="start")
    return {"error": f}

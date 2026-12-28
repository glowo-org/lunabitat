"""expectation: the average of a quantity that chance decides, of a function of it, and of a sum."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Expected value", "vi": "Kỳ vọng (expected value)"}
ALSO = ["mean of a random variable", "mathematical expectation", "probability-weighted average", "weighted mean",
        "long-run average", "linearity of expectation", "law of the unconscious statistician", "LOTUS"]

TEXT = {
    "en": r"""The **expected value** (or expectation) $E[X]$ of a quantity $X$ that chance decides is its average, with the probabilities as weights. Multiply every value by its probability, and add up:

$$
E[X] = \sum_x x \cdot P(X = x)
$$

The mean of many draws settles at this number.

For example, a workshop makes square rugs with side $X$: 1 m with probability 0.2, 2 m with 0.5, 4 m with 0.3:

$$
E[X] = 0.2 \cdot 1 + 0.5 \cdot 2 + 0.3 \cdot 4 = 2.4
$$

No rug has this side.

**A function of $X$.** Put every value into the function first, then average. The average area is

$$
E[X^2] = 0.2 \cdot 1^2 + 0.5 \cdot 2^2 + 0.3 \cdot 4^2 = 7
$$

![Each column is as high as its probability. With the columns as weights on it, each line would balance at the average (green). Dashed orange: the average side, squared.](figure:balance)

**Averages add**, for any constants $a, b, c$:

$$
E[aX + bY + c] = a\,E[X] + b\,E[Y] + c
$$

$X$ and $Y$ may depend on each other, as area and side do. At 1 hour per square metre and 3 per metre of side, a rug takes $7 + 3 \cdot 2.4 = 14.2$ hours on average.

**The trap.** In general, do not put the average into the function: the average area is 7, not $2.4^2 = 5.76$.""",
    "vi": r"""**Kỳ vọng (expected value)** $E[X]$ của một đại lượng ngẫu nhiên $X$ là trung bình có trọng số của nó, với trọng số là các xác suất. Nhân mỗi giá trị với xác suất của nó, rồi cộng lại:

$$
E[X] = \sum_x x \cdot P(X = x)
$$

Khi lấy ngẫu nhiên rất nhiều lần, trung bình của các giá trị nhận được sẽ ổn định ở con số này.

Ví dụ, một xưởng dệt những tấm thảm hình vuông có cạnh $X$: 1 m với xác suất 0.2, 2 m với xác suất 0.5, 4 m với xác suất 0.3:

$$
E[X] = 0.2 \cdot 1 + 0.5 \cdot 2 + 0.3 \cdot 4 = 2.4
$$

Không tấm thảm nào có cạnh đúng bằng số này.

**Hàm của $X$.** Đưa từng giá trị vào hàm trước, rồi mới lấy trung bình. Diện tích trung bình là

$$
E[X^2] = 0.2 \cdot 1^2 + 0.5 \cdot 2^2 + 0.3 \cdot 4^2 = 7
$$

![Mỗi cột cao bằng xác suất của nó. Nếu các cột là những quả cân đặt trên đường thẳng, mỗi đường sẽ thăng bằng tại trung bình (xanh lá). Nét đứt màu cam: bình phương của cạnh trung bình.](figure:balance)

**Có thể cộng các trung bình với nhau**, với mọi hằng số $a, b, c$:

$$
E[aX + bY + c] = a\,E[X] + b\,E[Y] + c
$$

$X$ và $Y$ có thể phụ thuộc nhau, như diện tích và cạnh. Nếu mỗi mét vuông mất 1 giờ và mỗi mét cạnh mất 3 giờ, thì trung bình một tấm thảm mất $7 + 3 \cdot 2.4 = 14.2$ giờ.

**Chỗ dễ sai.** Nói chung, đừng đưa trung bình vào hàm: diện tích trung bình là 7, không phải $2.4^2 = 5.76$.""",
}

WORDS = {
    "en": {"side": "side $X$ (m)", "area": "area $X^2$ (m²)", "average": "average"},
    "vi": {"side": "cạnh $X$ (m)", "area": "diện tích $X^2$ (m²)", "average": "trung bình"},
}

#: The sides of a rug and their probabilities.
SIDES = [(1, 0.2), (2, 0.5), (4, 0.3)]


def figures(p, lang):
    """The probabilities as columns over the sides and, below, over the areas, with the average as the point of balance."""
    w, left, width, step, tall = WORDS[lang], 14, 320, 150, 150
    f = canvas(left + width + 22, 2 * step + 14)
    mean = sum(x * chance for x, chance in SIDES)
    for k, (name, power) in enumerate(((w["side"], 1), (w["area"], 2))):
        base = k * step + 104
        at = lambda v: left + v / 4 ** power * width
        f.segment((left, base), (left + width + 14, base), "gray", width=1.2)
        f.note((left + width + 14, base - tall * 0.5 - 12), name, "ink", anchor="end")
        for x, chance in SIDES:
            c, high = at(x ** power), chance * tall
            f.polygon([(c - 8, base), (c + 8, base), (c + 8, base - high), (c - 8, base - high)], "blue", opacity=0.3, width=1.2)
            f.note((c, base - high), f"{chance:g}", "blue", offset=(0, -10))
            f.note((c, base), f"{x ** power}", "ink", offset=(0, 14))
        average = sum(x ** power * chance for x, chance in SIDES)
        c = at(average)
        f.polygon([(c, base + 1), (c - 7, base + 13), (c + 7, base + 13)], "green", opacity=0.6, width=1.2)
        f.note((c, base + 13), f"{w['average']} {average:g}", "green", offset=(0, 17))
        if power == 2:
            c = at(mean ** 2)
            f.segment((c, base), (c, base - 22), "orange", width=1.6, dashed=True)
            f.note((c, base - 22), f"${mean:g}^2 = {mean ** 2:g}$", "orange", offset=(6, -6), anchor="start")
    return {"balance": f}

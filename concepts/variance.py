"""variance: the mean of the squared distances from the mean, divided by N or by N - 1."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Variance", "vi": "Phương sai (variance)"}
ALSO = ["standard deviation", "spread"]

TEXT = {
    "en": r"""The **variance** of a list of numbers says how far they spread around their mean. It is the mean of the squared distances from the mean $\mu$:

$$
\sigma^2 = \frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2
$$

It is 0 when all the numbers are equal. Its square root $\sigma$ is the **standard deviation**, in the same unit as the numbers.

For example, 1, 2, 4, 5, 8 have the mean 4. The squared distances are 9, 4, 0, 1, 16, which add up to 30, so the variance is $30 / 5 = 6$.

![Each distance from the mean (dashed) as the side of a square. The variance is the mean area (green).](figure:squares)

**The trap.** There are two versions:

- **Population** variance divides by $N$, as above. `np.var` does this.
- **Sample** variance divides by $N - 1$: here $30 / 4 = 7.5$. It estimates the variance of a larger set from a few of its values. In numpy it is the option `ddof=1`.

The page says which one it uses.""",
    "vi": r"""**Phương sai** của một dãy số cho biết các số phân tán bao xa quanh trung bình của chúng. Nó là trung bình của bình phương khoảng cách từ mỗi số đến trung bình $\mu$:

$$
\sigma^2 = \frac{1}{N} \sum_{i=1}^{N} (x_i - \mu)^2
$$

Nó bằng 0 khi mọi số đều bằng nhau. Căn bậc hai của nó, $\sigma$, là **độ lệch chuẩn (standard deviation)**, có cùng đơn vị với các số.

Ví dụ, 1, 2, 4, 5, 8 có trung bình là 4. Bình phương các khoảng cách là 9, 4, 0, 1, 16, cộng lại được 30, nên phương sai là $30 / 5 = 6$.

![Mỗi khoảng cách đến trung bình (nét đứt) là cạnh của một hình vuông. Phương sai là diện tích trung bình (xanh lá).](figure:squares)

**Chỗ dễ sai.** Có hai phiên bản:

- Phương sai **tổng thể (population)** chia cho $N$, như ở trên. `np.var` tính theo cách này.
- Phương sai **mẫu (sample)** chia cho $N - 1$: ở đây là $30 / 4 = 7.5$. Nó ước lượng phương sai của một tập lớn hơn từ một ít giá trị lấy ra từ tập đó. Trong numpy, đó là tuỳ chọn `ddof=1`.

Mỗi trang sẽ nói rõ dùng phiên bản nào.""",
}

WORDS = {
    "en": {"mean": "mean", "variance": "variance"},
    "vi": {"mean": "trung bình", "variance": "phương sai"},
}

VALUES = [1, 2, 4, 5, 8]


def figures(p, lang):
    """Every value at its height, its distance from the mean as a square, and the square of the mean area."""
    words, unit, gap = WORDS[lang], 24, 13
    mean = sum(VALUES) / len(VALUES)
    variance = sum((v - mean) ** 2 for v in VALUES) / len(VALUES)
    level = 22 + (max(VALUES) - mean) * unit  # the height of the mean on the page
    sides = [abs(v - mean) * unit for v in VALUES]
    root = variance ** 0.5 * unit
    left = 16
    split = left + sum(sides) + len(sides) * gap  # the values end here, the mean area follows
    f = canvas(split + 16 + root + 6, level + (mean - min(VALUES)) * unit + 22)
    f.segment((left - 8, level), (split + 16 + root, level), "gray", width=1.4, dashed=True)
    f.note((left - 8, level), words["mean"], "ink", offset=(0, -11), anchor="start")
    x = left
    for v, side in zip(VALUES, sides):
        y = level - (v - mean) * unit
        if side:
            f.polygon([(x, level), (x + side, level), (x + side, y), (x, y)], "blue", width=1.2)
            f.label((x + side / 2, (y + level) / 2), f"{(v - mean) ** 2:g}", "blue")
        f.point((x, y), r=3.6)
        f.note((x, y), str(v), "ink", offset=(0, 14 if v < mean else -14))
        x += side + gap
    x = split + 16
    f.polygon([(x, level), (x + root, level), (x + root, level - root), (x, level - root)], "green", width=1.6)
    f.label((x + root / 2, level - root / 2), f"{variance:g}", "green")
    f.note((x + root / 2, level), words["variance"], "green", offset=(0, 14))
    return {"squares": f}

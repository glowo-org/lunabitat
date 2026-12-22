"""vector-projection, in short: what See why opens."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Projection onto a direction", "vi": "Hình chiếu lên một hướng"}
ALSO = ["vector projection", "orthogonal projection", "projection onto a line"]

TEXT = {
    "en": r"""The projection $p$ of $v$ onto $d$ is its shadow on the line along $d$:

$$p = \frac{v \cdot d}{d \cdot d}\, d$$

The rest $r = v - p$ stands at a [right angle](concept:dot-product) to $d$, so ${r \cdot d = 0}$.

- **Distance** from the tip of $v$ to the line: $\lVert r \rVert$, with $\lVert p \rVert^2 + \lVert r \rVert^2 = \lVert v \rVert^2$.
- **Mirror image** across the line: $p - r = 2p - v$.
- Line through $A$ and $B$, point $Q$: ${d = B - A}$, ${v = Q - A}$.

**The trap.** Divide by $d \cdot d$, the squared length, not the length. Every arrow along the line gives the same shadow.

![](figure:try)""",
    "vi": r"""Hình chiếu $p$ của $v$ lên $d$ là cái bóng của $v$ trên đường thẳng dọc theo $d$:

$$p = \frac{v \cdot d}{d \cdot d}\, d$$

Phần còn lại $r = v - p$ [vuông góc](concept:dot-product) với $d$, nên ${r \cdot d = 0}$.

- **Khoảng cách** từ đầu mút của $v$ tới đường thẳng: $\lVert r \rVert$, với $\lVert p \rVert^2 + \lVert r \rVert^2 = \lVert v \rVert^2$.
- **Ảnh đối xứng** qua đường thẳng: $p - r = 2p - v$.
- Đường thẳng qua $A$ và $B$, điểm $Q$: lấy ${d = B - A}$, ${v = Q - A}$.

**Chỗ dễ sai.** Phải chia cho $d \cdot d$, tức bình phương độ dài, không phải cho độ dài. Mọi mũi tên dọc theo đường thẳng đều cho cùng một cái bóng.

![](figure:try)""",
}

LABELS = {
    "en": {"hint": "Drag v and d. Purple is the shadow p, the dashed line is the rest r. Put d at (−4, 2), then at (2, −1): p stays. Its length gets a minus sign when p points against d."},
    "vi": {"hint": "Kéo v và d. Màu tím là cái bóng p, đường nét đứt là phần còn lại r. Đặt d ở (−4, 2), rồi ở (2, −1): p đứng yên. Độ dài mang dấu trừ khi p ngược hướng với d."},
}


def figures(p, lang):
    return {"try": Widget("vectors", {"a": [-2, 1], "b": [-2, 3.5], "range": 5, "snap": 0.5, "show": ["projection", "dot"], "names": ["d", "v"], "labels": LABELS[lang]}, lang=lang)}

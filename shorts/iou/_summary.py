"""iou, in short: what See why opens, with two boxes to move."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "IoU of two boxes", "vi": "IoU của hai hộp"}
ALSO = ["intersection over union", "Jaccard index", "box overlap"]

TEXT = {
    "en": r"""**IoU** (intersection over union) says how much two boxes overlap, from 0 to 1:

$$\mathrm{IoU} = \frac{\text{intersection}}{\text{A} + \text{B} - \text{intersection}}$$

The bottom is the union: add the areas of A and B, and the shared part is counted twice, so take it away once.

The intersection is a box too. Its width is the smaller right end minus the larger left end; its height works the same way.

**The trap.** Where there is a gap, that difference is negative. Make each one at least 0 before you multiply.

![](figure:try)""",
    "vi": r"""**IoU** (intersection over union) cho biết hai hộp chồng lên nhau nhiều đến đâu, từ 0 đến 1:

$$\mathrm{IoU} = \frac{\text{phần giao}}{\text{A} + \text{B} - \text{phần giao}}$$

Mẫu số là phần hợp: cộng diện tích A và B thì phần giao bị tính hai lần, nên trừ đi một lần.

Phần giao cũng là một hộp. Bề rộng của nó bằng mép phải nhỏ hơn trừ mép trái lớn hơn; chiều cao tính tương tự.

**Chỗ dễ sai.** Ở chiều có khoảng hở, hiệu đó âm. Phải chặn từng hiệu không cho nhỏ hơn 0 trước khi nhân.

![](figure:try)""",
}

LABELS = {
    "en": {"width": "width", "height": "height", "intersection": "intersection", "union": "union", "reset": "Reset", "plane": "Two boxes on a grid",
           "hint": "Drag a box, or focus one and use the arrow keys."},
    "vi": {"width": "bề rộng", "height": "chiều cao", "intersection": "phần giao", "union": "phần hợp", "reset": "Làm lại", "plane": "Hai hộp trên lưới ô vuông",
           "hint": "Kéo một hộp, hoặc chọn một hộp rồi dùng các phím mũi tên."},
}


def figures(p, lang):
    return {"try": Widget("box-iou", {"size": [11, 8], "a": [1, 1, 6, 5], "b": [4, 3, 7, 6], "labels": LABELS[lang]})}

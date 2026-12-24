"""hsv, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "HSV", "vi": "HSV"}
ALSO = ["hue", "saturation", "colour space", "color space"]

TEXT = {
    "en": r"""HSV separates the colour from the brightness. Sort $R, G, B$ into $\max$, $\mathrm{mid}$, $\min$:

- $V = \max$, how bright.
- $S = (\max - \min) / \max$, how pure. Gray has 0.
- $H$ is an angle: red 0, green 120, blue 240. Start at the largest channel and move towards the second largest by $60 \cdot (\mathrm{mid} - \min) / (\max - \min)$.

A shadow changes only $V$. Red sits at both ends, near 0 and near 360. For gray pixels the hue means nothing.

![](figure:try)""",
    "vi": r"""HSV tách màu ra khỏi độ sáng. Xếp $R, G, B$ thành $\max$, $\mathrm{mid}$, $\min$:

- $V = \max$, sáng bao nhiêu.
- $S = (\max - \min) / \max$, thuần bao nhiêu. Màu xám có $S = 0$.
- $H$ là một góc: đỏ 0, xanh lá 120, xanh dương 240. Bắt đầu từ kênh lớn nhất rồi đi về phía kênh lớn thứ hai một góc $60 \cdot (\mathrm{mid} - \min) / (\max - \min)$.

Bóng râm chỉ làm đổi $V$. Màu đỏ nằm ở cả hai đầu, gần 0 và gần 360. Với điểm ảnh xám, sắc độ không có nghĩa.

![](figure:try)""",
}

LABELS = {
    "en": {"h": "H", "s": "S", "v": "V", "shade": "Shadow: × 0.5", "white": "Add 0.1 to all", "reset": "Reset", "none": "none (gray)", "hint": "The angle is the hue, the distance from the centre the saturation."},
    "vi": {"h": "H", "s": "S", "v": "V", "shade": "Bóng râm: × 0.5", "white": "Cộng 0.1 vào cả ba", "reset": "Làm lại", "none": "không có (xám)", "hint": "Góc là sắc độ, khoảng cách tới tâm là độ bão hoà."},
}


def figures(p, lang):
    return {"try": Widget("hsv", {"rgb": [0.8, 0.5, 0.2], "labels": LABELS[lang]})}

"""color-spaces, in short: what See why opens, with a colour to change and its hue, saturation and value."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Gray and HSV", "vi": "Mức xám và HSV"}
ALSO = ["HSV", "hue", "saturation", "colour space", "color space"]

TEXT = {
    "en": r"""A **colour space** writes a colour as numbers.

**Gray** ([luma](concept:luma)) keeps the brightness: $Y = {0.299R + 0.587G + 0.114B}$, roughly 0.3, 0.6, 0.1. The weights sum to 1 and follow the colour, not the position: BGR stores blue first.

**HSV** sorts the channels:

- $V = \max$ (value), how bright.
- $S = (\max - \min) / \max$ (saturation), how pure.
- $H$ (hue) is an angle: red 0, green 120, blue 240. From the largest channel, go ${60 \cdot (\mathrm{mid} - \min) / (\max - \min)}$ towards the middle one.

A shadow changes only $V$. Red is near 0 and 360. Gray has no hue.

![](figure:try)""",
    "vi": r"""**Không gian màu** là một cách ghi màu bằng các con số.

**Mức xám** ([luma](concept:luma)) chỉ giữ độ sáng: $Y = {0.299R + 0.587G + 0.114B}$, làm tròn là 0.3, 0.6, 0.1. Các trọng số cộng lại bằng 1 và đi theo màu, không theo vị trí: BGR lưu xanh dương trước.

**HSV** xếp ba kênh theo độ lớn:

- $V = \max$ (value), sáng bao nhiêu.
- $S = (\max - \min) / \max$ (độ bão hoà, saturation), thuần bao nhiêu.
- $H$ (sắc độ, hue) là một góc: đỏ 0, xanh lá 120, xanh dương 240. Từ góc của kênh lớn nhất, đi ${60 \cdot (\mathrm{mid} - \min) / (\max - \min)}$ độ về phía kênh ở giữa.

Bóng râm chỉ làm đổi $V$. Màu đỏ ở gần 0 và gần 360. Màu xám không có sắc độ.

![](figure:try)""",
}

LABELS = {
    "en": {"h": "H", "s": "S", "v": "V", "shade": "Shadow: × 0.5", "white": "Add 0.1 to all", "reset": "Reset", "none": "none (gray)", "hint": "The angle is the hue, the distance from the centre the saturation."},
    "vi": {"h": "H", "s": "S", "v": "V", "shade": "Bóng râm: × 0.5", "white": "Cộng 0.1 vào cả ba", "reset": "Làm lại", "none": "không có", "hint": "Góc là sắc độ, khoảng cách tới tâm là độ bão hoà."},
}


def figures(p, lang):
    return {"try": Widget("hsv", {"rgb": [0.8, 0.5, 0.2], "labels": LABELS[lang]})}

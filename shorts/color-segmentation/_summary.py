"""color-segmentation, in short: what See why opens, with two conditions to switch and move on a few colours."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Colour segmentation", "vi": "Phân vùng theo màu"}
ALSO = ["color thresholding", "colour thresholding", "color mask", "colour mask", "cv2.inRange"]

TEXT = {
    "en": r"""**Colour segmentation** makes a mask with a rule on the channels of each pixel. For red:

$$R - \max(G, B) > t$$

Red must stand above **both** other channels, so subtract the larger one. White and gray give 0. Put $t$ in the gap between the pixels you want and the reddest of the others.

- High $R$ alone lets white and yellow in. This rule alone can let dark red in. Join the two with `&`: a pixel must pass both.
- Yellow has two high channels. Test the smaller: $\min(R, G) - B > t$.

![](figure:try)""",
    "vi": r"""**Phân vùng theo màu** tạo mask bằng một quy tắc trên các kênh của từng điểm ảnh. Với màu đỏ:

$$R - \max(G, B) > t$$

Kênh đỏ phải cao hơn **cả hai** kênh kia, nên ta trừ kênh lớn hơn. Trắng và xám cho 0. Đặt ngưỡng $t$ vào khoảng trống giữa những điểm ảnh cần giữ và điểm đỏ nhất trong số còn lại.

- Chỉ đòi $R$ cao thì trắng và vàng lọt vào. Chỉ dùng quy tắc trên thì đỏ sẫm có thể lọt vào. Nối hai điều kiện bằng `&`: điểm ảnh phải đạt cả hai.
- Màu vàng có hai kênh cao. Hãy xét kênh nhỏ hơn: $\min(R, G) - B > t$.

![](figure:try)""",
}

#: the colour, and its name for a screen reader
PIXELS = [
    ((1, 0.1, 0.1), "bright red", "đỏ tươi"),
    ((0.5, 0.1, 0.1), "dark red", "đỏ sẫm"),
    ((1, 0.8, 0.8), "pink", "hồng"),
    ((1, 0.9, 0.1), "yellow", "vàng"),
    ((1, 1, 1), "white", "trắng"),
    ((0.4, 0.4, 0.4), "gray", "xám"),
]
LABELS = {
    "en": {"mask": "mask", "empty": "empty", "reset": "Reset", "hint": "Switch a condition off, or move its threshold. Which colours get in?"},
    "vi": {"mask": "mask", "empty": "rỗng", "reset": "Làm lại", "hint": "Tắt một điều kiện, hoặc kéo ngưỡng của nó. Những màu nào lọt vào?"},
}


def figures(p, lang):
    pixels = [{"rgb": rgb, "name": vi if lang == "vi" else en} for rgb, en, vi in PIXELS]
    return {"try": Widget("color-rule", {"pixels": pixels, "bright": 0.8, "red": 0.3, "labels": LABELS[lang]})}

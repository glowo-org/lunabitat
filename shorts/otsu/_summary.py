"""otsu, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "Otsu's threshold", "vi": "Ngưỡng Otsu"}
ALSO = ["automatic threshold", "threshold", "binarization"]

TEXT = {
    "en": r"""Otsu tries every threshold $t$. Pixels with value $\le t$ are class 0, the others class 1. It keeps the $t$ with the highest between-class variance:

$$\omega_0 \cdot \omega_1 \cdot (\mu_0 - \mu_1)^2$$

The $\omega$ are the fractions of pixels in each class, the $\mu$ their means. So it likes means far apart and classes of similar size. Several thresholds can tie. If the gray levels of object and background overlap, no single threshold separates them.

![](figure:try)""",
    "vi": r"""Otsu thử mọi ngưỡng $t$. Điểm ảnh có giá trị $\le t$ thuộc lớp 0, còn lại thuộc lớp 1. Nó chọn $t$ cho phương sai giữa hai lớp lớn nhất:

$$\omega_0 \cdot \omega_1 \cdot (\mu_0 - \mu_1)^2$$

$\omega$ là tỉ lệ điểm ảnh của mỗi lớp, $\mu$ là trung bình của lớp. Nên nó thích hai trung bình cách xa nhau và hai lớp to gần bằng nhau. Có thể có nhiều ngưỡng cùng điểm. Nếu mức xám của vật và nền chồng lên nhau thì không ngưỡng nào tách được.

![](figure:try)""",
}

LABELS = {
    "en": {"class0": "class 0", "class1": "class 1", "score": "score of each threshold", "best": "the best", "jump": "Go to the best threshold", "hint": "Move t. The triangles are the two means."},
    "vi": {"class0": "lớp 0", "class1": "lớp 1", "score": "điểm của từng ngưỡng", "best": "cao nhất", "jump": "Tới ngưỡng tốt nhất", "hint": "Kéo t. Hai tam giác là trung bình của hai lớp."},
}


def figures(p, lang):
    return {"try": Widget("otsu", {"counts": [1, 3, 6, 8, 6, 3, 1, 0, 1, 2, 3, 5, 6, 4, 2, 1], "t": 3, "labels": LABELS[lang]})}

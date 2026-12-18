"""otsu, in short: what See why opens."""

TEXT = {
    "en": r"""Otsu tries every threshold $t$. Pixels with value $\le t$ are class 0, the others class 1. It keeps the $t$ with the highest between-class variance:

$$\omega_0 \cdot \omega_1 \cdot (\mu_0 - \mu_1)^2$$

The $\omega$ are the fractions of pixels in each class, the $\mu$ their means. So it likes means far apart and classes of similar size. Several thresholds can tie. If the gray levels of object and background overlap, no single threshold separates them.""",
    "vi": r"""Otsu thử mọi ngưỡng $t$. Điểm ảnh có giá trị $\le t$ thuộc lớp 0, còn lại thuộc lớp 1. Nó chọn $t$ cho phương sai giữa hai lớp lớn nhất:

$$\omega_0 \cdot \omega_1 \cdot (\mu_0 - \mu_1)^2$$

$\omega$ là tỉ lệ điểm ảnh của mỗi lớp, $\mu$ là trung bình của lớp. Nên nó thích hai trung bình cách xa nhau và hai lớp to gần bằng nhau. Có thể có nhiều ngưỡng cùng điểm. Nếu mức xám của vật và nền chồng lên nhau thì không ngưỡng nào tách được.""",
}

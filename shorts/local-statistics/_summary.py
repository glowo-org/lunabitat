"""local-statistics, in short: what See why opens."""

COMPOSER = "Opus 5.6"

TITLE = {"en": "Statistics of every window", "vi": "Thống kê trên từng cửa sổ"}
ALSO = ["local mean", "local variance", "windowed statistics", "moving average", "box filter"]

TEXT = {
    "en": r"""**Local statistics** are the mean, variance or covariance of the window around each pixel. All of them come from window means:

$$\sigma^2 = \overline{x^2} - \bar{x}^2 \qquad \sigma_{xy} = \overline{xy} - \bar{x}\,\bar{y}$$

Build one [integral image](concept:integral-images) for each thing you average: $x$, $x^2$, $xy$. Then any window takes the same time. Counting works too: sum a mask of 0 and 1.

A maximum or a median is not made of sums, so this cannot give it.

**The trap.** $\overline{x^2}$ is not $\bar{x}^2$: square each pixel first, then average.""",
    "vi": r"""**Thống kê cục bộ** là trung bình, phương sai hoặc hiệp phương sai của cửa sổ quanh mỗi điểm ảnh. Tất cả đều tính được từ các trung bình trên cửa sổ:

$$\sigma^2 = \overline{x^2} - \bar{x}^2 \qquad \sigma_{xy} = \overline{xy} - \bar{x}\,\bar{y}$$

Mỗi thứ cần lấy trung bình thì dựng một [ảnh tích phân](concept:integral-images): $x$, $x^2$, $xy$. Khi đó cửa sổ to hay nhỏ đều tốn thời gian như nhau. Đếm cũng được: cộng một mask gồm 0 và 1.

Giá trị lớn nhất và trung vị không dựng từ các tổng, nên cách này không tính được.

**Chỗ dễ sai.** $\overline{x^2}$ khác $\bar{x}^2$: bình phương từng điểm ảnh trước, rồi mới lấy trung bình.""",
}

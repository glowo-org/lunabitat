"""local-statistics, in short: what See why opens."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Statistics of every window", "vi": "Thống kê trên từng cửa sổ"}
ALSO = ["local mean", "local variance", "windowed statistics", "moving average", "box filter"]

TEXT = {
    "en": r"""**Local statistics** are the mean, variance or covariance of the window around each pixel. All come from window means (the bars):

$$\sigma^2 = \overline{x^2} - \bar{x}^2 \qquad \sigma_{xy} = \overline{xy} - \bar{x}\,\bar{y}$$

$x$ and $y$ are two images. Build one [integral image](concept:integral-images) for each thing you average: $x$, $x^2$, $xy$. Then any window takes the same time. To count, sum a mask of 0 and 1. A maximum or median cannot come from sums.

**The trap.** At the [border](concept:boundary-handling) the window is cut: centred on the top row, $5 \times 5$ keeps 3 rows. Divide by the pixels left.""",
    "vi": r"""**Thống kê cục bộ** là trung bình, phương sai hoặc hiệp phương sai của cửa sổ quanh mỗi điểm ảnh. Tất cả tính được từ các trung bình trên cửa sổ (dấu gạch trên đầu):

$$\sigma^2 = \overline{x^2} - \bar{x}^2 \qquad \sigma_{xy} = \overline{xy} - \bar{x}\,\bar{y}$$

$x$ và $y$ là hai ảnh. Mỗi thứ cần lấy trung bình thì dựng một [ảnh tích phân](concept:integral-images): $x$, $x^2$, $xy$. Khi đó cửa sổ to hay nhỏ đều tốn thời gian như nhau. Muốn đếm thì cộng một mask gồm 0 và 1. Giá trị lớn nhất và trung vị không tính được từ các tổng.

**Chỗ dễ sai.** Ở [biên](concept:boundary-handling), cửa sổ bị cắt: cửa sổ $5 \times 5$ có tâm ở hàng đầu chỉ còn 3 hàng. Hãy chia cho số điểm ảnh còn lại.""",
}

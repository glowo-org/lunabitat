"""local-statistics, in short: what See why opens."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Statistics of every window", "vi": "Thống kê trên từng cửa sổ"}
ALSO = ["local mean", "local variance", "windowed statistics", "moving average", "box filter"]

TEXT = {
    "en": r"""**Local statistics** describe a window around each pixel. The bars are means over the same pixels in the window.

$$\sigma^2 = \overline{x^2} - \bar{x}^2 \qquad \sigma_{xy} = \overline{xy} - \bar{x}\,\bar{y}$$

For variance of image $x$ and covariance with $y$, build [integral images](concept:integral-images) of $x$, $y$, $x^2$ and $xy$. Each sum then takes constant time. To count, sum a binary mask.

With [clipped windows](concept:boundary-handling), divide by the remaining pixel count. A $5 \times 5$ window centred on the top row keeps three rows if the image has at least three.""",
    "vi": r"""**Thống kê cục bộ** mô tả cửa sổ quanh mỗi điểm ảnh. Dấu gạch trên đầu chỉ trung bình trên cùng tập điểm ảnh trong cửa sổ.

$$\sigma^2 = \overline{x^2} - \bar{x}^2 \qquad \sigma_{xy} = \overline{xy} - \bar{x}\,\bar{y}$$

Để tính phương sai ảnh $x$ và hiệp phương sai với ảnh $y$, lập [ảnh tích phân](concept:integral-images) cho $x$, $y$, $x^2$ và $xy$. Mỗi tổng khi ấy tính trong thời gian hằng số. Muốn đếm thì cộng mask nhị phân.

Nếu dùng cửa sổ cắt ở [biên](concept:boundary-handling), chia cho số điểm ảnh còn lại. Cửa sổ $5 \times 5$ có tâm ở hàng đầu còn ba hàng nếu ảnh cao ít nhất ba hàng.""",
}

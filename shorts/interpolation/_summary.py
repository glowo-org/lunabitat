"""interpolation, in short: what See why opens, with a row of pixels to resize by nearest neighbour."""
from draw import Widget

REVIEWER = "Opus 5.6"

TITLE = {"en": "Nearest and bilinear interpolation", "vi": "Nội suy: điểm gần nhất và song tuyến tính"}
ALSO = ["nearest neighbour", "nearest neighbor", "bilinear interpolation", "resampling"]

TEXT = {
    "en": r"""**Interpolation** gives an image values between its pixels. **Nearest neighbour** copies: output pixel $i$ takes the input pixel its centre falls into:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

At a tie, take the pixel to the right or below. Rows and columns each use their own $n_{in}$ and $n_{out}$. Copying keeps label masks valid. Averaging labels 1 and 3 could invent class 2.

**Bilinear** mixes the four input pixels around that centre, the nearer the more: smoother photos, with new values in between.

![](figure:try)""",
    "vi": r"""**Nội suy** cho ảnh giá trị ở giữa các điểm ảnh. **Điểm gần nhất (nearest)** thì chép: điểm ảnh ra số $i$ lấy điểm ảnh vào mà tâm của nó rơi vào:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

Nếu tâm nằm trên ranh giới, chọn điểm bên phải hoặc phía dưới. Hàng và cột, mỗi chiều dùng $n_{in}$ và $n_{out}$ của riêng nó. Sao chép giữ đúng nhãn trong mask. Lấy trung bình nhãn 1 và 3 có thể tạo ra lớp 2 không có trong ảnh.

**Song tuyến tính (bilinear)** thì trộn bốn điểm ảnh vào quanh tâm đó, điểm càng gần càng được tính nhiều: ảnh chụp mượt hơn, và có giá trị mới ở giữa.

![](figure:try)""",
}

LABELS = {
    "en": {"in": "input", "out": "output", "centres": "half-pixel centres", "plain": "", "corners": "", "hint": "The dots show where the output centres fall on the input row. Enlarging copies some pixels more than once, shrinking skips some."},
    "vi": {"in": "ảnh vào", "out": "ảnh ra", "centres": "tâm lệch nửa điểm ảnh", "plain": "", "corners": "", "hint": "Các chấm cho biết tâm các điểm ảnh ra nằm ở đâu trên hàng đầu vào. Phóng to thì có điểm ảnh được chép nhiều lần, thu nhỏ thì có điểm ảnh bị bỏ qua."},
}


def figures(p, lang):
    return {"try": Widget("resize", {"n_in": 4, "n_out": 6, "min": 1, "align": "centres", "choose": ["centres"], "edge": True, "labels": LABELS[lang]})}

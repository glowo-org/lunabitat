"""interpolation, in short: what See why opens, with a row of pixels to resize by nearest neighbour."""
from draw import Widget

REVIEWER = "Opus 5.6"

TITLE = {"en": "Nearest and bilinear interpolation", "vi": "Nội suy: điểm gần nhất và song tuyến tính"}
ALSO = ["nearest neighbour", "nearest neighbor", "bilinear interpolation", "resampling"]

TEXT = {
    "en": r"""**Interpolation** gives an image values between its pixels. **Nearest neighbour** copies: output pixel $i$ takes the input pixel its centre falls into:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

Rows and columns each use their own $n_{in}$ and $n_{out}$. No new value appears. That makes photos blocky, and it is what label masks need: the average of class 1 and class 3 would be class 2, which is not there.

**Bilinear** mixes the four input pixels around that centre, the nearer the more: smoother photos, with new values in between.

![](figure:try)""",
    "vi": r"""**Nội suy** cho ảnh giá trị ở giữa các điểm ảnh. **Điểm gần nhất (nearest)** thì chép: điểm ảnh ra số $i$ lấy điểm ảnh vào mà tâm của nó rơi vào:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

Hàng và cột, mỗi chiều dùng $n_{in}$ và $n_{out}$ của riêng nó. Không có giá trị mới nào xuất hiện. Vì vậy ảnh chụp bị vỡ khối, nhưng mask nhãn lại cần đúng như thế: trung bình của lớp 1 và lớp 3 sẽ là lớp 2, một lớp không hề có ở đó.

**Song tuyến tính (bilinear)** thì trộn bốn điểm ảnh vào quanh tâm đó, điểm càng gần càng được tính nhiều: ảnh chụp mượt hơn, và có giá trị mới ở giữa.

![](figure:try)""",
}

LABELS = {
    "en": {"in": "input", "out": "output", "centres": "half-pixel centres", "plain": "", "corners": "", "hint": "The dots are the centres of the output pixels. Enlarging copies some pixels more than once, shrinking skips some."},
    "vi": {"in": "ảnh vào", "out": "ảnh ra", "centres": "tâm lệch nửa điểm ảnh", "plain": "", "corners": "", "hint": "Các chấm là tâm của các điểm ảnh ra. Phóng to thì có điểm ảnh được chép nhiều lần, thu nhỏ thì có điểm ảnh bị bỏ qua."},
}


def figures(p, lang):
    return {"try": Widget("resize", {"n_in": 5, "n_out": 8, "align": "centres", "choose": ["centres"], "edge": True, "labels": LABELS[lang]})}

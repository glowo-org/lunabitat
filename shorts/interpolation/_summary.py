"""nearest-interpolation, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "Nearest-neighbour interpolation", "vi": "Nội suy điểm gần nhất (nearest)"}
ALSO = ["nearest neighbour", "nearest neighbor", "resampling"]

TEXT = {
    "en": r"""Output pixel $i$ copies the input pixel its centre falls into:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

Rows and columns each use their own $n_{in}$ and $n_{out}$. It only copies, so no new value appears. That makes photos blocky, and it is what label masks need: the average of class 1 and class 3 would be class 2, which is not there.

![](figure:try)""",
    "vi": r"""Điểm ảnh ra số $i$ chép điểm ảnh vào mà tâm của nó rơi vào:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

Hàng và cột, mỗi chiều dùng $n_{in}$ và $n_{out}$ của riêng nó. Phép này chỉ chép, nên không có giá trị mới nào xuất hiện. Vì vậy ảnh chụp bị vỡ khối, nhưng mask nhãn lại cần đúng như thế: trung bình của lớp 1 và lớp 3 sẽ là lớp 2, một lớp không hề có ở đó.

![](figure:try)""",
}

LABELS = {
    "en": {"in": "input", "out": "output", "centres": "half-pixel centres", "plain": "", "corners": "", "hint": "The dots are the centres of the output pixels. Enlarging copies some pixels more than once, shrinking skips some."},
    "vi": {"in": "ảnh vào", "out": "ảnh ra", "centres": "tâm lệch nửa điểm ảnh", "plain": "", "corners": "", "hint": "Các chấm là tâm của các điểm ảnh ra. Phóng to thì có điểm ảnh được chép nhiều lần, thu nhỏ thì có điểm ảnh bị bỏ qua."},
}


def figures(p, lang):
    return {"try": Widget("resize", {"n_in": 5, "n_out": 8, "align": "centres", "choose": ["centres"], "edge": True, "labels": LABELS[lang]})}

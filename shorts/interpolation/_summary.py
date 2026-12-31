"""interpolation, in short: what See why opens, with a row of pixels to resize by nearest neighbour."""
from draw import Widget

REVIEWER = "Opus 5.6"

TITLE = {"en": "Nearest and bilinear interpolation", "vi": "Nội suy: điểm gần nhất và song tuyến tính"}
ALSO = ["nearest neighbour", "nearest neighbor", "bilinear interpolation", "resampling"]

TEXT = {
    "en": r'''**Nearest neighbour.** Map each output centre to $u=(i+0.5)n_{in}/n_{out}$ on the input, measured from its outer edge. Copy pixel $\lfloor u\rfloor$. Ties go right or below. Work along each axis separately. Copying preserves mask labels.

**Bilinear.** Clip $u-0.5$ to $[0,n_{in}-1]$. Its fractional parts $f_x,f_y$ set the weights for the four neighbours. Multiply one weight from each axis: $(1-f_x,f_x)$ and $(1-f_y,f_y)$.

![](figure:try)''',
    "vi": r'''**Điểm gần nhất.** Tâm điểm ảnh ra ứng với $u=(i+0.5)n_{in}/n_{out}$, đo từ mép ảnh vào. Chép điểm $\lfloor u\rfloor$. Đúng biên thì lấy bên phải hoặc dưới. Tính riêng hai chiều. Cách này giữ nguyên nhãn.

**Song tuyến tính.** Giới hạn $u-0.5$ trong $[0,n_{in}-1]$. Hai phần lẻ $f_x,f_y$ quyết định trọng số của bốn điểm lân cận. Nhân một trọng số từ mỗi chiều: $(1-f_x,f_x)$ và $(1-f_y,f_y)$.

![](figure:try)''',
}

LABELS = {
    "en": {"in": "input", "out": "output", "centres": "half-pixel centres", "plain": "", "corners": "", "hint": "Each dot marks an output centre. Its output colour shows which input pixel was copied."},
    "vi": {"in": "ảnh vào", "out": "ảnh ra", "centres": "tâm lệch nửa điểm ảnh", "plain": "", "corners": "", "hint": "Mỗi chấm đánh dấu một tâm điểm ảnh ra. Màu ở hàng ra cho biết điểm ảnh vào nào được chép."},
}


def figures(p, lang):
    return {"try": Widget("resize", {"n_in": 4, "n_out": 6, "min": 1, "align": "centres", "choose": ["centres"], "edge": True, "labels": LABELS[lang]})}

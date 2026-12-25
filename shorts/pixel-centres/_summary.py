"""pixel-centres, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "Pixel centres", "vi": "Tâm điểm ảnh"}
ALSO = ["pixel centers", "half-pixel offset", "align corners"]

TEXT = {
    "en": r"""When you resize, line up the **centres**. Measured from the edge, pixel $i$ covers $i$ to $i + 1$, so its centre is at $i + 0.5$:

$$x_{in} = (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} - 0.5$$

The last $-0.5$ goes back to indices, where pixel 0 has its centre at 0 and the middle of $n$ pixels is at $\tfrac{n - 1}{2}$. Reading at $i \cdot \tfrac{n_{in}}{n_{out}}$ shifts the whole image. When enlarging, the outermost centres fall outside $[0, n_{in} - 1]$: bilinear resizing clips them. **Align corners** is the other convention: first centre on first, last on last, with steps of $\tfrac{n_{in} - 1}{n_{out} - 1}$.

![](figure:try)""",
    "vi": r"""Khi đổi cỡ ảnh, hãy căn theo **tâm**. Tính từ mép, điểm ảnh $i$ phủ từ $i$ đến $i + 1$, nên tâm của nó ở $i + 0.5$:

$$x_{in} = (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} - 0.5$$

Số $-0.5$ ở cuối đưa về chỉ số: điểm ảnh 0 có tâm tại 0, và giữa một hàng $n$ điểm ảnh nằm ở $\tfrac{n - 1}{2}$. Đọc tại $i \cdot \tfrac{n_{in}}{n_{out}}$ thì cả ảnh bị dịch đi. Khi phóng to, các tâm ngoài cùng rơi ra ngoài đoạn $[0, n_{in} - 1]$: nội suy song tuyến tính (bilinear) kéo chúng về biên. **Align corners** là quy ước khác: tâm đầu trùng tâm đầu, tâm cuối trùng tâm cuối, mỗi bước dài $\tfrac{n_{in} - 1}{n_{out} - 1}$.

![](figure:try)""",
}

LABELS = {
    "en": {"in": "input", "out": "output", "centres": "half-pixel centres", "plain": "i · n_in / n_out", "corners": "align corners", "hint": "Each dot is where the input is read for one output pixel. Compare the three conventions."},
    "vi": {"in": "ảnh vào", "out": "ảnh ra", "centres": "tâm lệch nửa điểm ảnh", "plain": "i · n_in / n_out", "corners": "align corners", "hint": "Mỗi chấm là chỗ trên ảnh vào mà một điểm ảnh ra lấy giá trị. So sánh ba quy ước."},
}


def figures(p, lang):
    return {"try": Widget("resize", {"n_in": 9, "n_out": 3, "align": "centres", "labels": LABELS[lang]})}

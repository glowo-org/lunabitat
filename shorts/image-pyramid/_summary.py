"""image-pyramid, in short: what See why opens, with fine stripes to halve with and without the blur."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Image pyramid", "vi": "Kim tự tháp ảnh (image pyramid)"}
ALSO = ["Gaussian pyramid", "multiscale pyramid", "cv2.pyrDown"]

TEXT = {
    "en": r"""An **image pyramid** is a stack of ever smaller copies of an image. Level 0 is the image.

For the next level, **blur**, then keep rows and columns 0, 2, 4, …: half the height, half the width.

- $n$ rows become $\lceil n / 2 \rceil$, at every level.
- Pixel $(i, j)$ was $(2i, 2j)$ before halving. At level $L$, a pixel is $2^L$ image pixels wide.
- All smaller levels together have a third of the image's pixels.

**The trap.** Without the blur, fine detail vanishes or becomes false patterns: **aliasing**.

![](figure:try)""",
    "vi": r"""**Kim tự tháp ảnh** là một chồng các bản sao ngày càng nhỏ của một ảnh. Tầng 0 là chính ảnh gốc.

Để có tầng tiếp theo, **làm mờ**, rồi giữ các hàng và cột 0, 2, 4, …: cao một nửa, rộng một nửa.

- $n$ hàng còn $\lceil n / 2 \rceil$ hàng, ở tầng nào cũng vậy.
- Điểm ảnh $(i, j)$ vốn là $(2i, 2j)$ trước khi giảm nửa. Ở tầng $L$, một điểm ảnh rộng bằng $2^L$ điểm ảnh gốc.
- Mọi tầng nhỏ hơn cộng lại có số điểm ảnh bằng một phần ba ảnh gốc.

**Chỗ dễ sai.** Không làm mờ thì chi tiết mịn biến mất hoặc thành hoa văn không có thật: **răng cưa (aliasing)**.

![](figure:try)""",
}

LABELS = {
    "en": {"image": "image", "bare": "halved without a blur", "blurred": "blurred before each halving", "columns": "{n} columns", "width": "stripe width",
           "times": "halvings", "pixel": "1 small pixel = {n} columns", "stripe": "1 stripe = {n} × 1 small pixel",
           "hint": "Orange dots: the columns that are kept. Make the stripes finer, or halve again."},
    "vi": {"image": "ảnh gốc", "bare": "giảm nửa, không làm mờ", "blurred": "làm mờ trước mỗi lần giảm nửa", "columns": "{n} cột", "width": "độ rộng sọc",
           "times": "số lần giảm nửa", "pixel": "1 điểm ảnh nhỏ = {n} cột", "stripe": "1 sọc = {n} điểm ảnh nhỏ",
           "hint": "Chấm cam: các cột được giữ lại. Thử cho sọc hẹp hơn, hoặc giảm nửa thêm lần nữa."},
}


def figures(p, lang):
    return {"try": Widget("halving", {"columns": 80, "width": 3, "widths": [1, 8], "times": 2, "labels": LABELS[lang]})}

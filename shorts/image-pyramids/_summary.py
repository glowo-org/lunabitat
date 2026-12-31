"""image-pyramid, in short: what See why opens, with fine stripes to halve with and without the blur."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Image pyramid", "vi": "Kim tự tháp ảnh (image pyramid)"}
ALSO = ["Gaussian pyramid", "multiscale pyramid", "cv2.pyrDown"]

TEXT = {
    "en": r"""Level 0 is the original image. For each smaller **Gaussian pyramid** level, first blur both axes with `[1, 4, 6, 4, 1]/16`. Reflect without repeating the edge pixel. Keep rows and columns 0, 2, 4, …

- $n$ rows become $\lceil n/2 \rceil$. Likewise for columns.
- At level $L$, centres are $2^L$ original pixels apart.

Skipping blur can erase fine detail or create false patterns (**aliasing**).

![](figure:try)""",
    "vi": r"""Ảnh gốc là mức 0. Để tạo mỗi mức nhỏ hơn trong **kim tự tháp Gauss**, trước hết làm mờ theo hai chiều với `[1, 4, 6, 4, 1]/16`. Đệm phản chiếu, không lặp điểm biên. Giữ hàng và cột 0, 2, 4, …

- $n$ hàng còn $\lceil n/2 \rceil$. Cột cũng vậy.
- Ở mức $L$, hai tâm liên tiếp cách nhau $2^L$ điểm ảnh gốc.

Bỏ bước làm mờ có thể làm mất chi tiết nhỏ hoặc tạo hoa văn giả (**aliasing**).

![](figure:try)""",
}

LABELS = {
    "en": {"image": "image", "bare": "halved without a blur", "blurred": "blurred before each halving", "columns": "{n} columns", "width": "stripe width",
           "times": "halvings", "pixel": "Kept centres are {n} columns apart in the original",
           "hint": "Orange dots: the columns that are kept. Make the stripes finer, or halve again."},
    "vi": {"image": "ảnh gốc", "bare": "giảm nửa, không làm mờ", "blurred": "làm mờ trước mỗi lần giảm nửa", "columns": "{n} cột", "width": "độ rộng sọc",
           "times": "số lần giảm nửa", "pixel": "Hai tâm được giữ liên tiếp cách nhau {n} cột trên ảnh gốc",
           "hint": "Chấm cam: các cột được giữ lại. Thử cho sọc hẹp hơn, hoặc giảm nửa thêm lần nữa."},
}


def figures(p, lang):
    return {"try": Widget("halving", {"columns": 81, "reflect": True, "width": 3, "widths": [1, 8], "times": 2, "labels": LABELS[lang]})}

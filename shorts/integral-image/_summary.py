"""integral-image, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "Integral image", "vi": "Ảnh tích phân"}
ALSO = ["summed-area table", "prefix sum", "box sum"]

TEXT = {
    "en": r"""$S[y, x]$ is the sum of `image[:y, :x]`, everything above and to the left. An extra first row and column of zeros make the indices fit.

The sum of `image[y0:y1, x0:x1]` takes four lookups, however large the window is:

$$S[y_1, x_1] - S[y_0, x_1] - S[y_1, x_0] + S[y_0, x_0]$$

The last one comes back because it was subtracted twice. Build the table with `cumsum(0).cumsum(1)`, in a dtype that can hold the sum of the whole image.

Means, counts and, with a second table of the squares, variances come from such sums. A maximum or a median does not.

![](figure:try)""",
    "vi": r"""$S[y, x]$ là tổng của `image[:y, :x]`, tức là mọi thứ phía trên và bên trái. Thêm một hàng đầu và một cột đầu toàn số 0 thì chỉ số khớp luôn.

Tổng của `image[y0:y1, x0:x1]` chỉ cần đọc bốn giá trị, dù cửa sổ to đến đâu:

$$S[y_1, x_1] - S[y_0, x_1] - S[y_1, x_0] + S[y_0, x_0]$$

Số cuối được cộng lại vì đã bị trừ hai lần. Dựng bảng bằng `cumsum(0).cumsum(1)`, với dtype chứa nổi tổng của cả ảnh.

Cái gì dựng từ các tổng đều đọc được như vậy: trung bình, số đếm, và phương sai nếu có thêm bảng của các bình phương. Giá trị lớn nhất và trung vị thì không.

![](figure:try)""",
}

LABELS = {
    "en": {"window": "the window", "once": "subtracted once", "twice": "subtracted twice", "hint": "Drag over the pixels to choose another window."},
    "vi": {"window": "cửa sổ", "once": "bị trừ một lần", "twice": "bị trừ hai lần", "hint": "Kéo trên các điểm ảnh để chọn cửa sổ khác."},
}


def figures(p, lang):
    return {"try": Widget("integral-image", {"image": [[2, 1, 3, 0, 1, 2, 4], [1, 4, 0, 2, 3, 1, 0], [3, 2, 1, 5, 2, 0, 1], [0, 1, 2, 3, 1, 4, 2], [2, 0, 3, 1, 2, 1, 3]], "window": [1, 2, 4, 5], "labels": LABELS[lang]})}

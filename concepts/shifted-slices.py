"""shifted-slices: a filter as a sum of shifted copies of the array, with a kernel whose entries each show their slice."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Shifted slices", "vi": "Lát cắt lệch"}
ALSO = ["shift and add", "offset slices", "image shifting"]

TEXT = {
    "en": r"""**Shifted slices** filter an image without a loop over its pixels: for each of the $k^2$ kernel entries, add one whole slice of the image, times that weight. Skip weights of 0.

The entry $(d_y, d_x)$ from the centre reads `image[y+dy, x+dx]` for every output `[y, x]` ([no flip](concept:convolution-2d)). With $r$ pixels of padding, `image[0, 0]` sits at `pad[r, r]`, so its slice is

`pad[r+dy:r+dy+h, r+dx:r+dx+w]`

**The trap.** Reading from the right ($d_x = 1$) moves the picture left, and the last column gets the padding.

![](figure:try)""",
    "vi": r"""**Lát cắt lệch** giúp lọc ảnh mà không phải lặp qua từng điểm ảnh: với mỗi ô trong $k^2$ ô của kernel, cộng cả một lát cắt của ảnh nhân với trọng số của ô đó. Trọng số 0 thì bỏ qua.

Ô lệch $(d_y, d_x)$ so với tâm đọc `image[y+dy, x+dx]` cho mọi vị trí ra `[y, x]` ([không lật kernel](concept:convolution-2d)). Khi đệm $r$ điểm ảnh, `image[0, 0]` nằm ở `pad[r, r]`, nên lát cắt là

`pad[r+dy:r+dy+h, r+dx:r+dx+w]`

**Chỗ dễ sai.** Đọc từ bên phải ($d_x = 1$) thì hình dịch sang trái, và cột cuối nhận phần đệm.

![](figure:try)""",
}

LABELS = {
    "en": {"entry": "kernel entry dy, dx", "pad": "pad", "part": "part", "image": "from the image", "zero": "padding",
           "hint": "Choose an entry of the kernel. The purple frame is the slice it reads."},
    "vi": {"entry": "ô của kernel dy, dx", "pad": "pad", "part": "part", "image": "từ ảnh", "zero": "phần đệm",
           "hint": "Chọn một ô của kernel. Khung tím là lát cắt mà ô đó đọc."},
}


def figures(p, lang):
    return {"try": Widget("shifted-slice", {"image": [[3, 1, 4, 2, 5], [9, 2, 6, 7, 3], [5, 8, 1, 4, 6], [2, 7, 9, 3, 8]], "at": [0, 1], "labels": LABELS[lang]})}

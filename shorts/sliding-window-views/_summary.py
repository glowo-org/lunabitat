"""sliding-windows, in short: what See why opens, with a window to move and its place among all of them."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Sliding windows", "vi": "Cửa sổ trượt"}
ALSO = ["sliding_window_view", "strided windows", "window view"]

TEXT = {
    "en": r"""**Sliding windows** are $k \times k$ pieces of an image, taken every $s$ pixels (**stride**).

Window $i$ covers pixels $i s$ to $i s + k - 1$. Along $n$ pixels, this many fit:

$$\left\lfloor \frac{n - k}{s} \right\rfloor + 1$$

**No loop over windows**: each of a window's $k^2$ offsets is one slice, one value per window:

`image[dy:dy+s*oh:s, dx:dx+s*ow:s]`

It has the output's shape, `(oh, ow)`. Stack the slices and reduce (max, median) along the new axis.

**The trap.** Pixels at the end, or between windows if $s > k$, may be in none. To centre a window on every pixel, [pad](concept:boundary-handling) first.

![](figure:try)""",
    "vi": r"""**Cửa sổ trượt** là các mảnh $k \times k$ của ảnh, mảnh sau cách mảnh trước $s$ điểm ảnh (**bước trượt**, stride).

Cửa sổ $i$ phủ điểm ảnh $i s$ đến $i s + k - 1$. Dọc $n$ điểm ảnh, số cửa sổ trọn vẹn:

$$\left\lfloor \frac{n - k}{s} \right\rfloor + 1$$

**Không lặp qua từng cửa sổ**: mỗi vị trí trong $k^2$ vị trí của cửa sổ là một lát cắt, mỗi cửa sổ một giá trị:

`image[dy:dy+s*oh:s, dx:dx+s*ow:s]`

Nó có kích thước của kết quả, `(oh, ow)`. Xếp các lát cắt lại rồi lấy max hoặc trung vị theo trục mới.

**Chỗ dễ sai.** Điểm ảnh ở cuối, hoặc giữa hai cửa sổ khi $s > k$, có thể không thuộc cửa sổ nào. Muốn điểm ảnh nào cũng là tâm cửa sổ thì [đệm](concept:boundary-handling) trước.

![](figure:try)""",
}

LABELS = {
    "en": {"k": "window k", "s": "stride s", "image": "image", "windows": "all windows", "window": "window", "rows": "rows", "columns": "columns", "to": "to",
           "down": "windows down", "across": "windows across", "start": "a window starts here", "outside": "in no window", "reset": "Reset",
           "hint": "Drag the window, or focus it and use the arrow keys. Or press a place on the right."},
    "vi": {"k": "cửa sổ k", "s": "bước s", "image": "ảnh", "windows": "mọi cửa sổ", "window": "cửa sổ", "rows": "hàng", "columns": "cột", "to": "đến",
           "down": "số cửa sổ theo chiều dọc", "across": "số cửa sổ theo chiều ngang", "start": "cửa sổ bắt đầu ở đây", "outside": "không thuộc cửa sổ nào", "reset": "Làm lại",
           "hint": "Kéo cửa sổ, hoặc chọn nó rồi dùng các phím mũi tên. Cũng có thể bấm vào một ô bên phải."},
}


def figures(p, lang):
    return {"try": Widget("sliding-window", {"size": [6, 7], "k": 3, "s": 2, "at": [1, 1], "k_range": [2, 4], "s_range": [1, 4], "labels": LABELS[lang]})}

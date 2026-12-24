"""sliding-windows, in short: what See why opens, with a window to move and its place among all of them."""
from draw import Widget

COMPOSER = "Opus 5.6"

TITLE = {"en": "Sliding windows", "vi": "Cửa sổ trượt"}
ALSO = ["sliding_window_view", "strided windows", "window view"]

TEXT = {
    "en": r"""**Sliding windows** are the $k \times k$ pieces of an image, taken every $s$ pixels (the **stride**).

Window $i$ covers pixels $i s$ to $i s + k - 1$. Along $n$ pixels, this many fit:

$$\left\lfloor \frac{n - k}{s} \right\rfloor + 1$$

**No loop over windows**: each of the $k^2$ offsets inside a window is one slice, with one value per window:

`image[dy:dy+s*oh:s, dx:dx+s*ow:s]`

It has the output's shape, `(oh, ow)`. Stack the slices and reduce along the stack's axis.

**The trap.** If $s > k$, some pixels are in no window. To centre a window on every pixel, [pad](concept:border-handling) first.

![](figure:try)""",
    "vi": r"""**Cửa sổ trượt** là các mảnh $k \times k$ của ảnh, mảnh sau cách mảnh trước $s$ điểm ảnh (**bước trượt**, stride).

Cửa sổ $i$ phủ từ điểm ảnh $i s$ đến $i s + k - 1$. Dọc theo $n$ điểm ảnh, số cửa sổ nằm trọn bên trong là:

$$\left\lfloor \frac{n - k}{s} \right\rfloor + 1$$

**Không lặp qua từng cửa sổ**: mỗi vị trí trong $k^2$ vị trí của cửa sổ là một lát cắt, có một giá trị cho mỗi cửa sổ:

`image[dy:dy+s*oh:s, dx:dx+s*ow:s]`

Lát cắt có kích thước của kết quả, `(oh, ow)`. Xếp các lát cắt lại rồi rút gọn theo trục vừa xếp.

**Chỗ dễ sai.** Nếu $s > k$ thì có điểm ảnh không thuộc cửa sổ nào. Muốn điểm ảnh nào cũng là tâm một cửa sổ thì [đệm](concept:border-handling) trước.

![](figure:try)""",
}

LABELS = {
    "en": {"k": "window k", "s": "stride s", "image": "image", "windows": "all windows", "window": "window", "rows": "rows", "columns": "columns", "to": "to",
           "down": "windows down", "across": "windows across", "start": "a window starts here", "outside": "in no window", "reset": "Reset",
           "hint": "Drag the window, or focus it and use the arrow keys. Or press a place on the right."},
    "vi": {"k": "cửa sổ k", "s": "bước s", "image": "ảnh", "windows": "mọi cửa sổ", "window": "cửa sổ", "rows": "hàng", "columns": "cột", "to": "đến",
           "down": "số cửa sổ dọc", "across": "số cửa sổ theo chiều ngang", "start": "cửa sổ bắt đầu ở đây", "outside": "không thuộc cửa sổ nào", "reset": "Làm lại",
           "hint": "Kéo cửa sổ, hoặc chọn nó rồi dùng các phím mũi tên. Cũng có thể bấm vào một ô bên phải."},
}


def figures(p, lang):
    return {"try": Widget("sliding-window", {"size": [6, 7], "k": 3, "s": 2, "at": [1, 1], "k_range": [2, 4], "s_range": [1, 4], "labels": LABELS[lang]})}

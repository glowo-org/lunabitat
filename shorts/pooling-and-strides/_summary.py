"""pooling, in short: what See why opens, with a window that shows which value it keeps and which it drops."""
from draw import Widget

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Pooling", "vi": "Gộp (pooling)"}
ALSO = ["max pooling", "average pooling", "MaxPool2d"]

TEXT = {
    "en": r"""**Pooling** shrinks a feature map: each [window](concept:sliding-window-views) becomes one number. **Max pooling** keeps its largest value, average pooling its mean.

- One high value makes the output high, however low the others are.
- The output does not say **where** the largest value was, or how often it occurred.
- So a peak can move inside a window and that output stays the same. When it crosses into another window, outputs can change.

**The trap.** The largest of only negative values is negative. Do not start the maximum at 0.

![](figure:try)""",
    "vi": r"""**Gộp** (pooling) thu nhỏ một bản đồ đặc trưng (feature map): mỗi [cửa sổ](concept:sliding-window-views) cho ra một số. **Max pooling** giữ giá trị lớn nhất, average pooling lấy trung bình.

- Chỉ cần một giá trị cao là kết quả cao, dù các giá trị khác thấp thế nào.
- Kết quả không cho biết giá trị lớn nhất nằm **ở đâu**, cũng không cho biết nó xuất hiện mấy lần.
- Vì vậy đỉnh dời chỗ trong một cửa sổ thì kết quả của cửa sổ đó giữ nguyên. Khi đỉnh sang cửa sổ khác thì kết quả có thể đổi.

**Chỗ dễ sai.** Khi mọi giá trị đều âm, số lớn nhất cũng âm. Đừng khởi tạo giá trị lớn nhất bằng 0.

![](figure:try)""",
}

LABELS = {
    "en": {"k": "window k", "s": "stride s", "map": "input", "output": "output", "window": "window", "kept": "the largest, kept",
           "dropped": "dropped", "outside": "in no window", "reset": "Reset",
           "hint": "Drag the window, or focus it and use the arrow keys. Or press a number of the output."},
    "vi": {"k": "cửa sổ k", "s": "bước s", "map": "đầu vào", "output": "kết quả", "window": "cửa sổ", "kept": "lớn nhất, được giữ",
           "dropped": "bị bỏ", "outside": "không thuộc cửa sổ nào", "reset": "Làm lại",
           "hint": "Kéo cửa sổ, hoặc chọn nó rồi dùng các phím mũi tên. Cũng có thể bấm vào một số của kết quả."},
}

# With k = 2 and s = 2: a window of negative values, one with two 8s at opposite corners, and a peak of 9.
MAP = [[1, 4, 2, 0, -3, -5], [3, 2, 6, 1, -2, -6], [8, 1, 5, 3, 0, 4], [2, 8, 4, 7, 1, 2], [0, 3, 9, 2, 5, 5], [1, 2, 6, 4, 3, 1]]


def figures(p, lang):
    return {"try": Widget("pooling", {"map": MAP, "k": 2, "s": 2, "at": [1, 1], "k_range": [2, 3], "s_range": [1, 3], "labels": LABELS[lang]})}

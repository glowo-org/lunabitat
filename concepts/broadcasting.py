"""broadcasting: arrays of different shapes combined without a loop, by repeating the sides of length 1."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Broadcasting", "vi": "Broadcasting"}
ALSO = ["pairwise operations", "vectorization", "np.newaxis"]

TEXT = {
    "en": r"""**Broadcasting** is how numpy combines arrays of different shapes without a loop: it repeats each array along the sides where its length is 1.

Align the two shapes **from the right**. Two lengths fit when they are equal or one of them is 1, and a missing one counts as 1. Otherwise numpy raises an error.

![Shape `(3, 1)` with `(4,)` gives `(3, 4)`: every pair at once. The gray numbers are the repeated ones.](figure:every_pair)

So an image `(H, W, 3)` times an array `(3,)` scales each channel by its number, and `(N, 1, 3)` with `(K, 3)` gives `(N, K, 3)`.

`None` adds a side of length 1: `x[:, None]` turns `(N,)` into `(N, 1)`, `x[None, :]` into `(1, N)`. `x[:, None] - y` is every value of `x` minus every value of `y`.

**The trap.** `(N,)` with `(N, 1)` gives `(N, N)`, and no error. The result can also be far larger than its inputs: for $N = 10\,000$ it takes 800 MB in `float64`. Compute the shape first.""",
    "vi": r"""**Broadcasting** là cách numpy kết hợp các mảng có kích thước khác nhau mà không cần vòng lặp: mỗi mảng được lặp lại theo những trục mà nó có độ dài 1.

Viết hai kích thước (shape) thẳng hàng **từ bên phải**. Hai độ dài khớp nhau khi chúng bằng nhau hoặc một trong hai là 1; trục bị thiếu được coi là dài 1. Nếu không khớp, numpy báo lỗi.

![Kích thước `(3, 1)` với `(4,)` cho `(3, 4)`: mọi cặp cùng một lúc. Các số màu xám là phần được lặp lại.](figure:every_pair)

Vì vậy, ảnh `(H, W, 3)` nhân với mảng `(3,)` là nhân mỗi kênh màu với một số riêng, còn `(N, 1, 3)` với `(K, 3)` cho `(N, K, 3)`.

`None` thêm một trục dài 1: `x[:, None]` đổi `(N,)` thành `(N, 1)`, `x[None, :]` thành `(1, N)`. Khi đó `x[:, None] - y` là mọi giá trị của `x` trừ mọi giá trị của `y`.

**Chỗ dễ sai.** `(N,)` với `(N, 1)` cho `(N, N)` mà không báo lỗi. Kết quả cũng có thể lớn hơn đầu vào rất nhiều: với $N = 10\,000$, nó chiếm 800 MB bộ nhớ ở `float64`. Hãy tính trước kích thước của kết quả.""",
}

A, B = [0, 10, 20], [1, 2, 3, 4]


def figures(p, lang):
    """a and b repeated to the same shape, and their sum."""
    rows, cols, cell, gap, top = range(len(A)), range(len(B)), 25, 18, 28
    f = canvas(12 * cell + 2 * gap + 8, top + 3 * cell + 6)
    left = [4 + k * (4 * cell + gap) for k in range(3)]
    f.matrix([[a] * 4 for a in A], at=(left[0], top), cell=cell, brackets=False,
             fills={(i, 0): "blue" for i in rows}, dim=[(i, j) for i in rows for j in cols if j])
    f.matrix([B] * 3, at=(left[1], top), cell=cell, brackets=False,
             fills={(0, j): "orange" for j in cols}, dim=[(i, j) for i in rows for j in cols if i])
    f.matrix([[a + b for b in B] for a in A], at=(left[2], top), cell=cell, brackets=False,
             fills={(i, j): "green" for i in rows for j in cols})
    for x, sign in ((left[1], "+"), (left[2], "=")):
        f.label((x - gap / 2, top + 1.5 * cell), sign, "gray")
    for x, text, ink in zip(left, ("(3, 1)", "(4,)", "(3, 4)"), ("blue", "orange", "green")):
        f.note((x + 2 * cell, top - 14), text, ink)
    return {"every_pair": f}

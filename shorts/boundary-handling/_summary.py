"""border-handling, in short: what See why opens, with one row and what each choice puts beside it."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Borders of an image", "vi": "Xử lý biên ảnh"}
ALSO = ["padding", "border mode", "edge handling", "boundary conditions"]

TEXT = {
    "en": r"""**Border handling** decides what a filter reads where its window sticks out of the image:

![Reflect does not repeat the edge pixel.](figure:row)

A window of odd size $k$ sticks out by $r = (k - 1) / 2$. Pad by $r$ on every side and the output keeps the image's size.

To leave the outside out, clip the slice: `max(0, y - r)` and `min(H, y + r + 1)`. A mean divides by the pixels left.

**The trap.** Padding counts: zeros darken a mean at the border. In an [erosion](concept:morphological-operations), padding 1 works like leaving out; in a dilation, padding 0.""",
    "vi": r"""**Xử lý biên** là chọn xem bộ lọc đọc gì ở chỗ cửa sổ thò ra ngoài ảnh:

![Đệm phản chiếu không lặp lại chính điểm biên.](figure:row)

Cửa sổ có kích thước lẻ $k$ thò ra $r = (k - 1) / 2$ điểm ảnh. Đệm $r$ điểm ảnh ở mỗi mép thì ảnh ra giữ nguyên kích thước.

Muốn bỏ qua phần ngoài ảnh thì giới hạn lát cắt: `max(0, y - r)` và `min(H, y + r + 1)`. Khi đó trung bình chia cho số điểm ảnh còn lại.

**Chỗ dễ sai.** Phần đệm cũng được tính: số 0 làm trung bình ở biên tối đi. Với [phép co](concept:morphological-operations), đệm 1 cho kết quả như khi bỏ qua; với phép giãn thì đệm 0.""",
}

WORDS = {
    "en": {"image": "image", "outside": "outside", "rows": ["zeros", "replicate", "reflect", "left out"]},
    "vi": {"image": "ảnh", "outside": "ngoài ảnh", "rows": ["đệm 0", "lặp biên", "phản chiếu", "bỏ qua"]},
}

ROW = [2, 7, 4, 9]
OUT = 2  # pixels shown outside each end


def figures(p, lang):
    """The same row four times, with the two values each choice reads beyond either end."""
    words, n = WORDS[lang], len(ROW)
    places = range(-OUT, n + OUT)
    inside = lambda i: 0 <= i < n
    mirror = lambda i: -i if i < 0 else 2 * (n - 1) - i
    beyond = [lambda i: 0, lambda i: ROW[min(max(i, 0), n - 1)], lambda i: ROW[mirror(i)], lambda i: ""]
    cell, left, top, step = 30, 84, 28, 40
    f = canvas(left + len(places) * cell + 6, top + 3 * step + cell + 6)
    for x, name in ((OUT / 2, "outside"), (OUT + n / 2, "image"), (OUT * 1.5 + n, "outside")):
        f.note((left + x * cell, top - 14), words[name], "ink")
    for k, (name, value) in enumerate(zip(words["rows"], beyond)):
        y = top + k * step
        f.matrix([[ROW[i] if inside(i) else value(i) for i in places]], at=(left, y), cell=cell, brackets=False,
                 fills={(0, j): "blue" if inside(i) else "orange" for j, i in enumerate(places) if inside(i) or value(i) != ""})
        f.note((left - 8, y + cell / 2), name, "ink", anchor="end")
    return {"row": f}

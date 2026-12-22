"""histogram: how many values fall in each bin, what that forgets, and where a value on an edge goes."""
from draw import canvas, grey

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Histogram", "vi": "Biểu đồ tần suất (histogram)"}
ALSO = ["bins", "bincount"]

TEXT = {
    "en": r"""A **histogram** counts how many values fall in each of a row of intervals, the **bins**. A grey image usually has one bin per grey level: entry $v$ is the number of pixels with value $v$, and the entries add up to the number of pixels.

![Two images with the same histogram: both have three pixels of level 3 (blue).](figure:two_images)

It forgets where the pixels are: move them around and it stays the same.

In numpy, `np.bincount(image.ravel(), minlength=256)` counts whole numbers from 0 up; without `minlength` the result ends at the largest value present. For other values, `np.histogram(x, bins=10, range=(0, 1))` cuts the range into equal bins, skips values outside it, and returns the counts and the edges.

**The trap.** A value on the edge between two bins counts in the upper one (an edge such as 0.3 is itself rounded). Only the last bin holds its upper edge too: `np.histogram([0, 1, 2], bins=[0, 1, 2])` gives the counts 1 and 2.""",
    "vi": r"""**Biểu đồ tần suất (histogram)** đếm xem có bao nhiêu giá trị rơi vào mỗi **khoảng (bin)** trong một dãy khoảng liền nhau. Với ảnh xám, thường mỗi mức xám là một khoảng: phần tử $v$ là số điểm ảnh có giá trị $v$, và tổng các phần tử bằng số điểm ảnh.

![Hai ảnh có cùng biểu đồ tần suất: ảnh nào cũng có ba điểm ảnh ở mức 3 (xanh dương).](figure:two_images)

Nó không nhớ các điểm ảnh nằm ở đâu: đổi chỗ chúng thì biểu đồ vẫn như cũ.

Trong numpy, `np.bincount(image.ravel(), minlength=256)` đếm các số nguyên từ 0 trở lên; không có `minlength` thì kết quả dừng ở giá trị lớn nhất có mặt. Với các giá trị khác, `np.histogram(x, bins=10, range=(0, 1))` chia đoạn đó thành các khoảng bằng nhau, bỏ qua giá trị nằm ngoài, rồi trả về các số đếm và các biên.

**Chỗ dễ sai.** Giá trị nằm đúng trên biên giữa hai khoảng được đếm vào khoảng phía trên (chính biên, như 0.3, cũng bị làm tròn). Chỉ khoảng cuối cùng chứa cả biên trên của nó: `np.histogram([0, 1, 2], bins=[0, 1, 2])` cho các số đếm 1 và 2.""",
}

WORDS = {
    "en": {"first": "image", "second": "another image", "count": "number of pixels", "level": "grey level"},
    "vi": {"first": "ảnh", "second": "ảnh khác", "count": "số điểm ảnh", "level": "mức xám"},
}

IMAGES = [[[0, 0, 1, 1],
           [0, 1, 1, 2],
           [1, 1, 2, 3],
           [1, 2, 3, 3]],
          [[1, 3, 0, 1],
           [2, 1, 1, 3],
           [0, 1, 2, 0],
           [3, 1, 2, 1]]]
MARKED = 3  # the level whose pixels and bar are blue


def figures(p, lang):
    """Two images of the same pixels in another order, and the one histogram of both."""
    words, cell, top, near = WORDS[lang], 23, 32, range(4)
    counts = [sum(v == level for row in IMAGES[0] for v in row) for level in near]
    f = canvas(344, 162)
    base, unit, wide = top + 4 * cell, 4 * cell / max(counts) - 1.5, 25
    for left, name, image in zip((6, 118), (words["first"], words["second"]), IMAGES):
        cells = {(i, j): v for i, row in enumerate(image) for j, v in enumerate(row)}
        f.matrix(image, at=(left, top), cell=cell, brackets=False, shade=1,
                 fills={at: grey(v, MARKED, dark=170) for at, v in cells.items() if v != MARKED},
                 strong=[at for at, v in cells.items() if v == MARKED])
        f.note((left + 2 * cell, top - 14), name, "ink")
    left = 236
    f.segment((left - 4, base), (left + 4 * wide, base), "gray", width=1.2)
    for v, n in enumerate(counts):
        x, ink = left + v * wide, "blue" if v == MARKED else "gray"
        f.polygon([(x, base), (x + wide - 5, base), (x + wide - 5, base - n * unit), (x, base - n * unit)], ink, opacity=0.3)
        f.note((x + (wide - 5) / 2, base - n * unit), str(n), ink, offset=(0, -9))
        f.note((x + (wide - 5) / 2, base), str(v), offset=(0, 12))
    f.note((left + 2 * wide - 3, 8), words["count"], "ink")
    f.note((left + 2 * wide - 3, base), words["level"], "ink", offset=(0, 27))
    return {"two_images": f}

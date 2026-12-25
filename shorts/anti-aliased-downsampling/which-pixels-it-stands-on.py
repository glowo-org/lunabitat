"""Which pixels of the large image one pixel of the next level depends on."""
from draw import canvas

KIND = "choice"
SECONDS = 25
SEED = "image-pyramid/which-pixels-it-stands-on"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 6
H, W = 9, 11


def make(rng):
    i, j = int(rng.integers(2, 4)), int(rng.integers(2, 5))
    # first and last row, first and last column of each block
    return {"i": i, "j": j, "blocks": [[2 * i - 2, 2 * i + 2, 2 * j - 2, 2 * j + 2], [i - 2, i + 2, j - 2, j + 2],
                                       [2 * i, 2 * i, 2 * j, 2 * j], [2 * i, 2 * i + 1, 2 * j, 2 * j + 1]]}


def check(p):
    import numpy as np

    # change one pixel of the large image at a time: does the small one notice?
    k = np.array([1, 4, 6, 4, 1]) / 16
    seen = set()
    for y in range(H):
        for x in range(W):
            image = np.zeros((H, W))
            image[y, x] = 1
            padded = np.pad(image, 2, mode="reflect")
            blurred = np.array([[(padded[a:a + 5, b:b + 5] * np.outer(k, k)).sum() for b in range(W)] for a in range(H)])
            if blurred[::2, ::2][p["i"], p["j"]] > 0:
                seen.add((y, x))
    assert [seen == {(y, x) for y in range(a, b + 1) for x in range(c, d + 1)} for a, b, c, d in p["blocks"]] == [True, False, False, False]


def figures(p, lang):
    def shown(block):
        a, b, c, d = block
        cell, left, top = 18, 24, 22
        f = canvas(left + W * cell + 6, top + H * cell + 6)
        f.matrix([[""] * W for _ in range(H)], at=(left, top), cell=cell, brackets=False, shade=0.5,
                 fills={(y, x): "orange" for y in range(a, b + 1) for x in range(c, d + 1)})
        for x in range(W):
            f.note((left + (x + 0.5) * cell, top - 10), str(x))
        for y in range(H):
            f.note((left - 11, top + (y + 0.5) * cell), str(y))
        return f

    return {f"b{k}": shown(block) for k, block in enumerate(p["blocks"])}


ASK = {
    "en": "For the next level of a pyramid, you blur with a $5 \\times 5$ kernel, then keep rows and columns 0, 2, 4, …. Which pixels of the large image (orange) go into the pixel in row {{ i }}, column {{ j }} of the small one? Count from 0.",
    "vi": "Để tạo tầng tiếp theo của kim tự tháp ảnh (image pyramid), bạn làm mờ bằng kernel $5 \\times 5$, rồi giữ các hàng và cột 0, 2, 4, …. Điểm ảnh ở hàng {{ i }}, cột {{ j }} của ảnh nhỏ được tính từ những điểm ảnh nào của ảnh lớn (màu cam)? Đếm từ 0.",
}
RIGHT = "![](figure:b0)"
WRONG = [
    ("![](figure:b1)", {"en": "That block is centred on row {{ i }}, column {{ j }} of the **large** image. Small row {{ i }} was large row {{ 2 * i }}.", "vi": "Khối đó có tâm ở hàng {{ i }}, cột {{ j }} của ảnh **lớn**. Hàng {{ i }} của ảnh nhỏ vốn là hàng {{ 2 * i }} của ảnh lớn."}),
    ("![](figure:b2)", {"en": "That would be halving without a blur. The blur mixes in the neighbours first.", "vi": "Đó là khi giảm một nửa mà không làm mờ. Phép làm mờ đã trộn các điểm lân cận vào trước."}),
    ("![](figure:b3)", {"en": "That is averaging blocks of $2 \\times 2$. Here the blur looks at $5 \\times 5$ pixels around the one that is kept.", "vi": "Đó là lấy trung bình từng khối $2 \\times 2$. Ở đây phép làm mờ nhìn $5 \\times 5$ điểm ảnh quanh điểm được giữ lại."}),
]
WHY = {
    "en": "The kept pixel is at row $2 \\cdot {{ i }} = {{ 2 * i }}$, column $2 \\cdot {{ j }} = {{ 2 * j }}$ of the blurred image. The blur reaches 2 pixels from there in every direction.",
    "vi": "Điểm được giữ nằm ở hàng $2 \\cdot {{ i }} = {{ 2 * i }}$, cột $2 \\cdot {{ j }} = {{ 2 * j }}$ của ảnh đã làm mờ. Từ đó, phép làm mờ với ra 2 điểm ảnh về mỗi phía.",
}
HINTS = [
    {"en": "Where was row {{ i }} before halving?", "vi": "Trước khi giảm nửa, hàng {{ i }} nằm ở đâu?"},
    {"en": r"How far does a $5 \times 5$ kernel reach?", "vi": r"Kernel $5 \times 5$ với ra xa đến đâu?"},
]

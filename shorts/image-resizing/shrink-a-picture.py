"""The result of shrinking a small black and white image 3 times, as pictures."""
from draw import bitmap

KIND = "choice"
SECONDS = 30
ALSO = ["interpolation"]
SEED = "nearest-interpolation/shrink-a-picture"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

H, W = 6, 9


def make(rng):
    while True:
        image = (rng.random((H, W)) < 0.5).astype(int)
        blocks = image.reshape(H // 3, 3, W // 3, 3)
        results = [blocks[:, 1, :, 1], blocks[:, 0, :, 0], (blocks.sum((1, 3)) > 4).astype(int), blocks[:, 2, :, 2]]
        if len({str(r.tolist()) for r in results}) == 4 and all(1 < r.sum() < r.size - 1 for r in results):
            return {"image": image.tolist(), "results": [r.tolist() for r in results]}


def check(p):
    import numpy as np

    image = np.array(p["image"])
    rows, cols = ((2 * np.arange(2) + 1) * H) // 4, ((2 * np.arange(3) + 1) * W) // 6
    want = image[np.ix_(rows, cols)].tolist()
    assert [r == want for r in p["results"]] == [True, False, False, False]


def figures(p, lang):
    return {"image": bitmap(p["image"], cell=22), **{f"r{k}": bitmap(r, cell=26) for k, r in enumerate(p["results"])}}


ASK = {
    "en": "![](figure:image)\n\nThis image has 6 rows and 9 columns. Nearest neighbour shrinks it to 2 rows and 3 columns: each output pixel copies the input pixel its centre falls into. What comes out?",
    "vi": "![](figure:image)\n\nẢnh này có 6 hàng và 9 cột. Phép nearest thu nhỏ nó còn 2 hàng và 3 cột: mỗi điểm ảnh ra chép điểm ảnh vào mà tâm của nó rơi vào. Kết quả là hình nào?",
}
RIGHT = "![](figure:r0)"
WRONG = [
    ("![](figure:r1)", {"en": "That copies the top left pixel of each $3 \\times 3$ block. The centre of an output pixel falls in the middle one.", "vi": "Hình này chép điểm trên cùng bên trái của mỗi khối $3 \\times 3$. Tâm của điểm ảnh ra rơi vào điểm ở giữa khối."}),
    ("![](figure:r2)", {"en": "That is the colour most common in each $3 \\times 3$ block. Nearest neighbour reads one pixel and ignores the other eight.", "vi": "Đó là màu chiếm đa số trong mỗi khối $3 \\times 3$. Nearest chỉ đọc một điểm và bỏ qua tám điểm còn lại."}),
    ("![](figure:r3)", {"en": "That copies the bottom right pixel of each $3 \\times 3$ block. The centre of an output pixel falls in the middle one.", "vi": "Hình này chép điểm dưới cùng bên phải của mỗi khối $3 \\times 3$. Tâm của điểm ảnh ra rơi vào điểm ở giữa khối."}),
]
WHY = {
    "en": "Each output pixel covers a block of $3 \\times 3$ input pixels, and its centre falls in the middle one. So only rows 1 and 4 and columns 1, 4 and 7 are read, counted from 0.",
    "vi": "Mỗi điểm ảnh ra phủ một khối $3 \\times 3$ điểm ảnh vào, và tâm của nó rơi vào điểm ở giữa. Nên chỉ hàng 1, 4 và cột 1, 4, 7 được đọc (đếm từ 0).",
}
HINTS = [
    {"en": "How big a block does one output pixel cover?", "vi": "Một điểm ảnh ra phủ một khối lớn cỡ nào?"},
    {"en": "Where in that block is the centre?", "vi": "Tâm nằm ở đâu trong khối đó?"},
]

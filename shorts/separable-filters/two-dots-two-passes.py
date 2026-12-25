"""What two passes of a maximum make of two white pixels."""
from draw import bitmap

KIND = "choice"
SECONDS = 25
SEED = "separable-filter/two-dots-two-passes"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 8
H, W = 8, 11


def spread(m, down, along):
    """Every pixel takes the largest value at most `down` rows and `along` columns away."""
    return [[max(m[a][b] for a in range(max(0, i - down), min(H, i + down + 1)) for b in range(max(0, j - along), min(W, j + along + 1)))
             for j in range(W)] for i in range(H)]


def make(rng):
    while True:
        (a, b), (c, d) = [(int(rng.integers(2, H - 2)), int(rng.integers(2, W - 2))) for _ in range(2)]
        if a == c or not 2 <= abs(b - d) <= 5:
            continue
        m = [[int((i, j) in ((a, b), (c, d))) for j in range(W)] for i in range(H)]
        across, up = spread(m, 0, 1), spread(m, 1, 0)
        cross = [[max(across[i][j], up[i][j]) for j in range(W)] for i in range(H)]
        return {"mask": m, "pictures": [spread(across, 1, 0), cross, across, spread(m, 2, 2)]}


def check(p):
    import numpy as np

    m = np.pad(np.array(p["mask"]), 1)
    rows = np.maximum(np.maximum(m[:, :-2], m[:, 1:-1]), m[:, 2:])
    out = np.maximum(np.maximum(rows[:-2], rows[1:-1]), rows[2:])
    assert [np.array_equal(out, np.array(g)) for g in p["pictures"]] == [True, False, False, False]


def figures(p, lang):
    return {"mask": bitmap(p["mask"], cell=16), **{f"r{k}": bitmap(g, cell=14) for k, g in enumerate(p["pictures"])}}


ASK = {
    "en": "![](figure:mask)\n\nFirst pass: every pixel takes the largest value among itself and its left and right neighbours. Second pass, on that result: the same with the neighbours above and below. White is 1, black is 0. What comes out?",
    "vi": "![](figure:mask)\n\nLượt đầu: mỗi điểm ảnh nhận giá trị lớn nhất trong chính nó và hai điểm sát bên trái, bên phải. Lượt sau, trên kết quả đó: làm như vậy với hai điểm sát phía trên, phía dưới. Trắng là 1, đen là 0. Kết quả là hình nào?",
}
RIGHT = "![](figure:r0)"
WRONG = [
    ("![](figure:r1)", {"en": "The corners are missing. The second pass starts from the widened dots, so all three pixels of each spread up and down.", "vi": "Thiếu các góc. Lượt sau bắt đầu từ các chấm đã rộng ra, nên cả ba điểm ảnh của mỗi chấm đều lan lên và xuống."}),
    ("![](figure:r2)", {"en": "That is the first pass alone. The second one is still to come.", "vi": "Đó mới là kết quả của lượt đầu. Còn lượt sau nữa."}),
    ("![](figure:r3)", {"en": "Each direction gets one pass only, so a dot grows by one pixel on each side, not two.", "vi": "Mỗi hướng chỉ có một lượt, nên mỗi phía của chấm chỉ thêm một điểm ảnh, không phải hai."}),
]
WHY = {
    "en": "The first pass makes each dot 3 pixels wide. The second makes that whole piece 3 pixels high. Together they are one maximum over a $3 \\times 3$ square.",
    "vi": "Lượt đầu làm mỗi chấm rộng 3 điểm ảnh. Lượt sau làm cả đoạn đó cao 3 điểm ảnh. Hai lượt gộp lại chính là lấy giá trị lớn nhất trên hình vuông $3 \\times 3$.",
}
HINTS = [
    {"en": "Follow one white pixel through both passes.", "vi": "Lần theo một điểm trắng qua cả hai lượt."},
    {"en": "After the first pass, what is there to spread?", "vi": "Sau lượt đầu, có những gì để lan tiếp?"},
]

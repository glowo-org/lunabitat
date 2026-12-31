"""Trace the source row and column of one pixel in a non-square resize."""
KIND = "choice"
SECONDS = 22
SEED = "nearest-interpolation/rows-and-columns"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SIZES = [(8, 9, 4, 3), (12, 8, 4, 4), (8, 12, 4, 4), (9, 8, 3, 4), (12, 9, 6, 3)]


def make(rng):
    H, W, h, w = SIZES[int(rng.integers(len(SIZES)))]
    i, j = int(rng.integers(1, h)), int(rng.integers(1, w))
    y, x = (2 * i + 1) * H // (2 * h), (2 * j + 1) * W // (2 * w)
    top, left = i * H // h, j * W // w
    return {"H": H, "W": W, "h": h, "w": w, "i": i, "j": j,
            "y": y, "x": x, "top": top, "left": left, "later_y": min(y + 1, H - 1), "later_x": min(x + 1, W - 1)}


def check(p):
    import numpy as np

    # Group the image into output-sized blocks and read the middle of each block.
    H, W, h, w = (p[k] for k in ("H", "W", "h", "w"))
    bh, bw = H // h, W // w
    a = np.arange(H * W).reshape(H, W)
    expected = a.reshape(h, bh, w, bw)[:, bh // 2, :, bw // 2][p["i"], p["j"]]
    y, x, top, left = (p[k] for k in ("y", "x", "top", "left"))
    assert [a[i, j] == expected for i, j in [(y, x), (y, left), (top, x), (top, left), (p["later_y"], p["later_x"])]] == [True, False, False, False, False]


ASK = {
    "en": "Resize an image of {{ H }} × {{ W }} pixels to {{ h }} × {{ w }} (rows × columns) with half-pixel centres. Output pixel `[{{ i }}, {{ j }}]` copies the input pixel containing its centre. At a boundary take the higher index. Which input pixel does it copy?",
    "vi": "Đổi cỡ ảnh {{ H }} × {{ W }} thành {{ h }} × {{ w }} (hàng × cột) theo quy ước tâm lệch nửa điểm ảnh. Điểm ảnh ra `[{{ i }}, {{ j }}]` chép điểm ảnh vào chứa tâm của nó. Nếu tâm đúng ở ranh giới, lấy hàng hoặc cột có chỉ số lớn hơn. Nó chép điểm ảnh nào?",
}
RIGHT = "`image[{{ y }}, {{ x }}]`"
WRONG = [
    ("`image[{{ y }}, {{ left }}]`", {"en": "The row is right. For the column, that uses the left edge instead of the centre.",
                                    "vi": "Hàng đúng. Với cột, cách đó dùng mép trái thay cho tâm."}),
    ("`image[{{ top }}, {{ x }}]`", {"en": "The column is right. For the row, that uses the top edge instead of the centre.",
                                    "vi": "Cột đúng. Với hàng, cách đó dùng mép trên thay cho tâm."}),
    ("`image[{{ later_y }}, {{ later_x }}]`",
     {"en": "That moves past the containing cell along an axis.",
      "vi": "Cách đó đi quá ô chứa tâm theo một trục."}),
]
WHY = {
    "en": "From the top and left edges, scale the centre by {{ H // h }} down and {{ W // w }} across. It lands in row {{ y }}, column {{ x }}.",
    "vi": "Tính từ mép trên và mép trái, nhân toạ độ tâm theo chiều dọc với {{ H // h }}, theo chiều ngang với {{ W // w }}. Tâm rơi vào hàng {{ y }}, cột {{ x }}.",
}

HINTS = [
    {"en": "Two axes, two resize ratios.", "vi": "Tỉ lệ theo chiều dọc và theo chiều ngang."},
    {"en": "Where is the centre of that output cell?", "vi": "Tâm của ô ra đó nằm ở đâu?"},
]

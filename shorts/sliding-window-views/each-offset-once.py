"""Count how many offset slices contain a source pixel."""
KIND = "number"
SECONDS = 25
SEED = "sliding-windows/each-offset-once"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    h, w = rng.choice([2, 3, 4], size=2, replace=False).tolist()
    y, x = rng.integers(0, 5, size=2).tolist()
    rows = min(y, 5 - h) - max(0, y - h + 1) + 1
    cols = min(x, 5 - w) - max(0, x - w + 1) + 1
    return {"h": h, "w": w, "y": y, "x": x, "rows": rows, "cols": cols,
            "answer": rows * cols}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    image = np.arange(25).reshape(5, 5)
    windows = sliding_window_view(image, (p["h"], p["w"]))
    seen = windows == image[p["y"], p["x"]]
    assert seen.any(axis=(1, 2, 3)).sum() == p["rows"]
    assert seen.any(axis=(0, 2, 3)).sum() == p["cols"]
    assert seen.any(axis=(0, 1)).sum() == p["answer"]


ASK = {
    "en": "Full {{ h }} × {{ w }} windows slide over a 5 × 5 image `I` with stride 1. The code stacks one slice per window offset. In how many of these slices does the source pixel `I[{{ y }}, {{ x }}]` appear?",
    "vi": "Cửa sổ {{ h }} × {{ w }} trượt trên ảnh `I` cỡ 5 × 5 với bước trượt 1 và phải nằm trọn trong ảnh. Mỗi vị trí trong cửa sổ ứng với một lát cắt. Điểm ảnh nguồn `I[{{ y }}, {{ x }}]` có mặt trong bao nhiêu lát cắt?",
}
ANSWER = "answer"
WHY = {
    "en": "The pixel fits in {{ rows }} window starts along rows and {{ cols }} along columns. Each of those windows sees it at a different offset, so it appears in {{ answer }} slices.",
    "vi": "Có {{ rows }} vị trí đặt cửa sổ theo hàng và {{ cols }} theo cột chứa điểm ảnh đó. Mỗi cửa sổ đọc nó ở một vị trí khác nhau, nên nó xuất hiện trong {{ answer }} lát cắt.",
}
HINTS = [
    {"en": "Which full windows contain that pixel?", "vi": "Những cửa sổ trọn vẹn nào chứa điểm ảnh đó?"},
]

"""Which single-value edits are hidden by a max-pooled window."""
KIND = "multi"
SECONDS = 20
SEED = "pooling/edits-with-same-maximum"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    peak = int(rng.integers(4, 10))
    base = [peak, peak - 1, peak - 2, peak - 3]
    tie, lower, raise_past = rng.permutation(base[1:]).tolist()
    flat = rng.permutation(base).tolist()
    return {"tile": [flat[:2], flat[2:]], "peak": peak,
            "keep": [[tie, peak], [lower, lower - 1]],
            "change": [[raise_past, peak + 1], [peak, peak - 1]]}


def check(p):
    import numpy as np

    window = np.array(p["tile"])

    def pooled(pair):
        old, new = pair
        edited = np.where(window == old, new, window)
        return int(edited.max())

    assert all(pooled(pair) == p["peak"] for pair in p["keep"])
    assert [pooled(pair) for pair in p["change"]] == [p["peak"] + 1, p["peak"] - 1]


ASK = {
    "en": "Max pooling takes this entire window ${{ tile | tex }}$. Which edits leave the output unchanged? Try each edit on the original window. Tick all.",
    "vi": "Max pooling dùng trọn cửa sổ ${{ tile | tex }}$. Thay đổi nào giữ nguyên kết quả? Xét từng thay đổi trên cửa sổ ban đầu. Chọn tất cả.",
}
RIGHT = [
    {"en": "Replace {{ keep[0][0] }} with {{ keep[0][1] }}.", "vi": "Thay {{ keep[0][0] }} bằng {{ keep[0][1] }}."},
    {"en": "Replace {{ keep[1][0] }} with {{ keep[1][1] }}.", "vi": "Thay {{ keep[1][0] }} bằng {{ keep[1][1] }}."},
]
WRONG = [
    ({"en": "Replace {{ change[0][0] }} with {{ change[0][1] }}.", "vi": "Thay {{ change[0][0] }} bằng {{ change[0][1] }}."},
     {"en": "The new value {{ change[0][1] }} is higher than the old maximum {{ peak }}.",
      "vi": "Giá trị mới {{ change[0][1] }} lớn hơn giá trị lớn nhất ban đầu là {{ peak }}."}),
    ({"en": "Replace {{ change[1][0] }} with {{ change[1][1] }}.", "vi": "Thay {{ change[1][0] }} bằng {{ change[1][1] }}."},
     {"en": "That lowers the only {{ peak }}. The new maximum is {{ change[1][1] }}.",
      "vi": "Bạn giảm ô duy nhất có giá trị {{ peak }}. Giá trị lớn nhất mới là {{ change[1][1] }}."}),
]
WHY = {
    "en": "Replacing {{ keep[0][0] }} with {{ peak }} ties the old maximum. Lowering {{ keep[1][0] }} to {{ keep[1][1] }} also leaves the original {{ peak }} in place.",
    "vi": "Thay {{ keep[0][0] }} bằng {{ peak }} tạo thêm một ô bằng giá trị lớn nhất cũ. Hạ {{ keep[1][0] }} xuống {{ keep[1][1] }} cũng giữ nguyên ô {{ peak }} ban đầu.",
}
HINTS = [
    {"en": "Only one value of the window gets out.", "vi": "Cả cửa sổ chỉ có một giá trị đi ra."},
]

"""Max pooling on negative values still keeps a negative value."""
KIND = "number"
SECONDS = 15
SEED = "pooling/negative-window"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    peak = int(rng.integers(-6, 0))
    a, b, c, d = rng.permutation([peak, peak - 1, peak - 3, peak - 4]).tolist()
    tile = [[a, b], [c, d]]
    return {"tile": tile, "answer": max(a, b, c, d),
            "mean": (a + b + c + d) // 4, "zero": 0, "far": min(a, b, c, d)}


def check(p):
    import numpy as np

    tile = np.array(p["tile"])
    assert np.sort(tile.ravel())[-1] == p["answer"] < p["zero"]
    assert tile.mean() == p["mean"] < p["answer"]


ASK = {
    "en": "Max pooling uses the entire $2 \\times 2$ window ${{ tile | tex }}$. What value does it return?",
    "vi": "Max pooling dùng trọn cửa sổ $2 \\times 2$ này: ${{ tile | tex }}$. Kết quả là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("zero", {"en": "Starting the maximum at 0 puts a value into the window that isn't there.",
              "vi": "Nếu khởi tạo giá trị lớn nhất bằng 0, bạn đã tính cả một giá trị không có trong cửa sổ."}),
    ("mean", {"en": "That is the mean of the window. Max pooling keeps the largest entry.",
              "vi": "Đó là trung bình của cửa sổ. Max pooling giữ giá trị lớn nhất."}),
    ("far", {"en": "That one is farthest from zero, which makes it the smallest of the four.",
             "vi": "Đó là giá trị xa số 0 nhất, tức là nhỏ nhất trong bốn giá trị."}),
]
WHY = {
    "en": "All four values are below zero. The largest entry in this window is {{ answer }}.",
    "vi": "Cả bốn giá trị đều âm. Giá trị lớn nhất trong cửa sổ này là {{ answer }}.",
}
HINTS = [
    {"en": "Largest, or farthest from zero?", "vi": "Lớn nhất, hay xa số 0 nhất?"},
]

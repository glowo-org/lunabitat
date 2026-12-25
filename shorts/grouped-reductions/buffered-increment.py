"""Predict the loss from repeated indices in an advanced-index increment."""
KIND = "number"
SECONDS = 20
SEED = "scatter-add/buffered-increment"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    start = int(rng.integers(1, 7))
    index, other = rng.choice(4, 2, replace=False).tolist()
    idx = [index, other, index, index]
    return {"start": start, "index": index, "idx": idx, "answer": start + int(index in idx),
            "each": start + idx.count(index)}


def check(p):
    import numpy as np

    a = np.full(4, p["start"])
    a[p["idx"]] += 1
    assert a[p["index"]] == p["answer"]
    b = np.full(4, p["start"])
    np.add.at(b, p["idx"], 1)
    assert b[p["index"]] == p["each"] != p["answer"]


ASK = {
    "en": "All four entries of `a` start at {{ start }}. Let `idx = [{{ idx | join(', ') }}]`. After `a[idx] += 1` in NumPy, what is `a[{{ index }}]`?",
    "vi": "Cả bốn phần tử của `a` ban đầu bằng {{ start }}. Cho `idx = [{{ idx | join(', ') }}]`. Sau lệnh `a[idx] += 1` trong NumPy, `a[{{ index }}]` bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("each", {"en":"That is the result of `np.add.at`, which really adds once per occurrence.","vi":"Đó là kết quả của `np.add.at`, lệnh cộng riêng cho từng lần chỉ số xuất hiện."}),
]
WHY = {
    "en": "NumPy reads the old value at each selected index, adds one to those values, then writes them back. Duplicate writes set the same new value.",
    "vi": "NumPy lấy các giá trị cũ, cộng 1 vào từng giá trị rồi ghi lại. Chỉ số trùng nhau được ghi cùng một giá trị mới.",
}
HINTS = [
    {"en": "Is this a loop over `idx`?", "vi": "Đây có phải vòng lặp qua `idx` không?"},
    {"en": "Why does NumPy also offer `np.add.at`?", "vi": "Vì sao NumPy còn có thêm `np.add.at`?"},
]

"""Add a batch of repeated bin indices to the counts already present."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    target, other = rng.choice(3, 2, replace=False).tolist()
    repeats = int(rng.integers(2, 5))
    while True:
        counts = rng.integers(1, 6, 3).tolist()
        if counts[target] + 1 != repeats:  # or the two slips would be one number
            break
    idx = rng.permutation([target] * repeats + [other]).tolist()
    return {"counts": counts, "target": target, "idx": idx,
            "answer": counts[target] + repeats, "reset": repeats, "once": counts[target] + 1}


def check(p):
    import numpy as np

    out = np.array(p["counts"])
    np.add.at(out, p["idx"], 1)
    assert out[p["target"]] == p["answer"] != p["reset"]


ASK = {
    "en": "`counts` already holds [{{ counts | join(', ') }}]. With `idx = [{{ idx | join(', ') }}]`, run `np.add.at(counts, idx, 1)`. What is `counts[{{ target }}]` now?",
    "vi": "`counts` đang là [{{ counts | join(', ') }}]. Với `idx = [{{ idx | join(', ') }}]`, chạy `np.add.at(counts, idx, 1)`. `counts[{{ target }}]` bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("reset", {"en":"That is the count in this batch alone. Add it to the existing count.","vi":"Đó là số đếm của lượt mới. Cần cộng thêm số đếm đã có."}),
    ("once", {"en": "That is what `counts[idx] += 1` would give. `np.add.at` adds 1 every time the index occurs.", "vi": "Đó là kết quả của `counts[idx] += 1`. Còn `np.add.at` cộng 1 cho mỗi lần chỉ số xuất hiện."}),
]
WHY = {
    "en": "Each occurrence contributes one to the existing count at its index.",
    "vi": "Mỗi lần một chỉ số xuất hiện, số đếm hiện có ở vị trí đó tăng 1.",
}
HINTS = [
    {"en": "`np.add.at` does not skip repeated indices. How often does {{ target }} occur in `idx`?", "vi": "`np.add.at` không bỏ qua chỉ số lặp lại. {{ target }} xuất hiện mấy lần trong `idx`?"},
    {"en": "The counting does not start from zero. What was in `counts[{{ target }}]` before?", "vi": "Việc đếm không bắt đầu từ số không. Trước đó `counts[{{ target }}]` là bao nhiêu?"},
]

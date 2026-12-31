"""Find the bound lost when a per-label scan overwrites its running edge."""
KIND = "number"
SECONDS = 20
SEED = "region-stats/one-pass-for-all-labels"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    k = int(rng.choice([1, 2]))
    left = bool(rng.integers(2))
    lo, mid, hi = sorted(rng.choice(8, size=3, replace=False).tolist())
    target = [lo, hi, mid] if left else [hi, lo, mid]
    other = rng.choice(8, size=2, replace=False).tolist()
    return {"k": k, "order": [k, 3 - k, k, 3 - k, k],
            "columns": [target[0], other[0], target[1], other[1], target[2]],
            "left": left, "answer": lo if left else hi, "last": mid}


def check(p):
    import numpy as np

    labels = np.array(p["order"])
    cols = np.array(p["columns"])
    chosen = cols[labels == p["k"]]
    assert (chosen.min() if p["left"] else chosen.max()) == p["answer"]
    assert chosen[-1] == p["last"] != p["answer"]


ASK = {
    "en": "A pixel scan reads labels `{{ order }}` at columns `{{ columns }}`, one pair at a time. The {{ 'left' if left else 'right' }} box edge for each label is overwritten with its latest column. What column should actually be stored for label {{ k }}?",
    "vi": "Một lượt quét đọc lần lượt các nhãn `{{ order }}` tại các cột `{{ columns }}`, mỗi lần một cặp. Biên {{ 'trái' if left else 'phải' }} của mỗi nhãn bị ghi đè bằng cột vừa đọc. Với nhãn {{ k }}, đúng ra phải lưu cột nào?",
}
ANSWER = "answer"
SLIPS = [
    ("last", {"en": "That is the last column read for this label. Its box includes earlier pixels too.", "vi": "Đó là cột đọc cuối cùng của nhãn này. Hộp của nó còn chứa các điểm ảnh đã đọc trước đó."}),
]
WHY = {
    "en": "Only columns for label {{ k }} update its box. The {{ 'left' if left else 'right' }} edge should keep the {{ 'smallest' if left else 'largest' }} of those columns, {{ answer }}.",
    "vi": "Chỉ các cột của nhãn {{ k }} mới cập nhật hộp của nhãn đó. Biên {{ 'trái' if left else 'phải' }} phải giữ cột {{ 'nhỏ nhất' if left else 'lớn nhất' }} trong số đó, tức là {{ answer }}.",
}
HINTS = [
    {"en": "Earlier columns of the same label.", "vi": "Các cột đã đọc trước đó của cùng nhãn."},
]

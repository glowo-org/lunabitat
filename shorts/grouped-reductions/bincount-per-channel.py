"""Find a flattened histogram key for a channel and bin."""
KIND = "number"
SECONDS = 20
SEED = "scatter-add/bincount-per-channel"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    b = int(rng.integers(4, 8))
    ch = int(rng.integers(1, 3))
    idx = int(rng.integers(1, b))
    answer = ch * b + idx
    return {"bins": b, "ch": ch, "idx": idx, "answer": answer,
            "added": ch + idx}


def check(p):
    import numpy as np

    counts = np.zeros((3, p["bins"]), dtype=int)
    counts[p["ch"], p["idx"]] = 1
    assert np.flatnonzero(counts.ravel()).tolist() == [p["answer"]]
    assert p["added"] != p["answer"]


ASK = {
    "en": "An RGB histogram has 3 channel rows and {{ bins }} bin columns. You count flat keys with `np.bincount`, then reshape in row order. What key should an observation in channel {{ ch }}, bin {{ idx }} use? Indices start at 0.",
    "vi": "Bảng tần suất RGB có 3 hàng ứng với các kênh và {{ bins }} cột ứng với các khoảng (bin). Bạn đếm chỉ số phẳng bằng `np.bincount` rồi reshape theo thứ tự từng hàng. Kênh {{ ch }}, khoảng {{ idx }} dùng chỉ số phẳng nào? Chỉ số bắt đầu từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("added", {"en": "Adding the indices allows different pairs to share a counter.", "vi": "Cộng hai chỉ số có thể khiến các cặp khác nhau dùng chung một ô đếm."}),
]
WHY = {
    "en": "Each earlier channel takes {{ bins }} counters. Skip those blocks, then move {{ idx }} places within channel {{ ch }} to reach {{ answer }}.",
    "vi": "Mỗi kênh trước đó chiếm {{ bins }} ô đếm. Bỏ qua các khối đó rồi dịch thêm {{ idx }} ô trong kênh {{ ch }} để đến chỉ số {{ answer }}.",
}
HINTS = [
    {"en": "The start of the channel's row.", "vi": "Vị trí đầu hàng của kênh đó."},
]

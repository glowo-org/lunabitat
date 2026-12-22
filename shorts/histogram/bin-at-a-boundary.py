"""Put a value just below or at an equal-width bin boundary."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    edge = 32 * int(rng.integers(1, 8))
    value = edge - int(rng.integers(2))
    return {"v": value, "answer": value * 8 // 256}


def check(p):
    import numpy as np

    counts, _ = np.histogram([p["v"]], bins=np.arange(0, 257, 32))
    assert np.flatnonzero(counts).tolist() == [p["answer"]]


ASK = {
    "en": "A channel uses eight equal bins for the values 0 to 255. Bins are numbered from 0. Which bin gets a pixel of value {{ v }}?",
    "vi": "Một kênh chia các giá trị từ 0 đến 255 thành tám khoảng (bin) bằng nhau, đánh số từ 0. Điểm ảnh có giá trị {{ v }} rơi vào khoảng nào?",
}
ANSWER = "answer"
WHY = {
    "en": "Each bin covers 32 integer values. The first value at each new boundary belongs to the bin that starts there.",
    "vi": "Mỗi khoảng chứa 32 giá trị nguyên. Giá trị đúng tại một mốc thuộc khoảng bắt đầu từ mốc đó.",
}
HINTS = [
    {"en": "How many values does each of the eight bins hold? That tells you where each bin starts.", "vi": "Mỗi khoảng trong tám khoảng chứa bao nhiêu giá trị? Từ đó suy ra mỗi khoảng bắt đầu ở đâu."},
    {"en": "Each bin holds 32 values, so the bins start at 0, 32, 64 and so on. How many whole times does 32 fit into {{ v }}?", "vi": "Mỗi khoảng chứa 32 giá trị, nên các khoảng bắt đầu ở 0, 32, 64… Trong {{ v }} có bao nhiêu lần trọn vẹn 32?"},
]

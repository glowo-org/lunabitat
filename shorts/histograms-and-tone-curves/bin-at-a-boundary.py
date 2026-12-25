"""Put a value just below or at an equal-width bin boundary."""
KIND = "number"
SECONDS = 20
SEED = "histogram/bin-at-a-boundary"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    edge = 32 * int(rng.integers(1, 8))
    value = edge - int(rng.integers(2))
    answer = value * 8 // 256
    return {"v": value, "starts": value == edge, "answer": answer, "beside": answer - 1 if value == edge else answer + 1}


def check(p):
    import numpy as np

    counts, _ = np.histogram([p["v"]], bins=np.arange(0, 257, 32))
    assert np.flatnonzero(counts).tolist() == [p["answer"]]


ASK = {
    "en": "A channel uses eight equal bins for the values 0 to 255. Bins are numbered from 0. Which bin gets a pixel of value {{ v }}?",
    "vi": "Một kênh chia các giá trị từ 0 đến 255 thành tám khoảng (bin) bằng nhau, đánh số từ 0. Điểm ảnh có giá trị {{ v }} rơi vào khoảng nào?",
}
ANSWER = "answer"
SLIPS = [
    ("beside", {"en": "{% if starts %}Bin {{ beside }} ends at {{ v - 1 }}. The value {{ v }} is the first one of the next bin.{% else %}Bin {{ beside }} starts at {{ v + 1 }}. The value {{ v }} is the last one before it.{% endif %}", "vi": "{% if starts %}Khoảng {{ beside }} kết thúc ở {{ v - 1 }}. Giá trị {{ v }} là giá trị đầu tiên của khoảng tiếp theo.{% else %}Khoảng {{ beside }} bắt đầu từ {{ v + 1 }}. Giá trị {{ v }} là giá trị cuối cùng trước nó.{% endif %}"}),
]
WHY = {
    "en": "Each bin holds 32 values, so divide {{ v }} by 32 and drop the remainder. A value where a bin starts belongs to that bin.",
    "vi": "Mỗi khoảng chứa 32 giá trị, nên lấy {{ v }} chia cho 32 rồi bỏ phần dư. Giá trị nằm đúng chỗ một khoảng bắt đầu thì thuộc khoảng đó.",
}
HINTS = [
    {"en": "How many values does one bin hold?", "vi": "Mỗi khoảng chứa bao nhiêu giá trị?"},
    {"en": "Is {{ v }} where a bin starts, or where one ends?", "vi": "{{ v }} là chỗ bắt đầu hay chỗ kết thúc của một khoảng?"},
]

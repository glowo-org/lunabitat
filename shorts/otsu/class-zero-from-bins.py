"""Count the low Otsu class from an equal-width channel histogram."""
from draw import canvas

KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"
ALSO = ["histogram"]


def make(rng):
    while True:
        counts = [int(n) for n in rng.integers(1, 6, size=4)]
        last = int(rng.choice([1, 2]))
        low, high = sum(counts[:last + 1]), sum(counts[last + 1:])
        if len({low, high, counts[last]}) == 3:  # a slip each, and none is the answer
            return {"counts": counts, "last": last, "threshold": 64 * (last + 1) - 1,
                    "low": low, "high": high, "one_bin": counts[last]}


def check(p):
    import numpy as np

    values = np.arange(256, dtype=int)
    # Include both ends of each bin so the threshold boundary is exercised.
    pixels = np.concatenate([np.resize(values[values * 4 // 256 == i][[0, -1]], count)
                             for i, count in enumerate(p["counts"])])
    assert np.bincount(pixels * 4 // 256, minlength=4).tolist() == p["counts"]
    assert np.count_nonzero(pixels <= p["threshold"]) == p["low"]
    assert len({p["low"], p["high"], p["one_bin"]}) == 3


def figures(p, lang):
    figure = canvas(220, 110)
    figure.segment((14, 78), (206, 78))
    for i, n in enumerate(p["counts"]):
        x, top = 35 + 50 * i, 78 - 9 * n
        figure.polygon([(x - 16, 78), (x - 16, top), (x + 16, top), (x + 16, 78)], opacity=0.3)
        figure.label((x, top - 11), str(n))
        figure.label((x, 94), f"Bin {i}" if lang == "en" else f"Ô {i}", upright=True)
    return {"hist": figure}


ASK = {
    "en": "![Histogram of one channel. Counts in bins 0 to 3: {{ counts | join(', ') }}.](figure:hist)\n\nThis histogram splits the values 0 to 255 into four equal bins. At threshold {{ threshold }}, how many pixels are in Otsu's class 0 (values up to and including the threshold)?",
    "vi": "![Biểu đồ tần suất (histogram) của một kênh. Số điểm ảnh từ ô 0 đến ô 3: {{ counts | join(', ') }}.](figure:hist)\n\nHistogram này chia các giá trị từ 0 đến 255 thành bốn ô (bin) bằng nhau. Với ngưỡng {{ threshold }}, lớp 0 của Otsu (các giá trị không lớn hơn ngưỡng) có bao nhiêu điểm ảnh?",
}
ANSWER = "low"
SLIPS = [
    ("high", {"en": "Those are the pixels above the threshold, in class 1.", "vi": "Đó là các điểm ảnh lớn hơn ngưỡng, thuộc lớp 1."}),
    ("one_bin", {"en": "Class 0 also includes every bin to the left of the one with the threshold.", "vi": "Lớp 0 còn gồm tất cả các ô nằm trước ô chứa ngưỡng."}),
]
WHY = {
    "en": "The threshold is the last value in bin {{ last }}. Counts from bin 0 through bin {{ last }} all go into class 0.",
    "vi": "Ngưỡng trùng với giá trị cuối của ô {{ last }}. Mọi điểm ảnh từ ô 0 đến hết ô {{ last }} đều thuộc lớp 0.",
}
HINTS = [
    {"en": "Each bin is 64 values wide. In which bin does {{ threshold }} lie, and is it at the start or at the end of that bin?", "vi": "Mỗi ô rộng 64 giá trị. Giá trị {{ threshold }} nằm trong ô nào, và nằm ở đầu hay ở cuối ô đó?"},
    {"en": "Class 0 holds all the values up to {{ threshold }}, so it is made of whole bins. Add up their counts.", "vi": "Lớp 0 gồm mọi giá trị từ {{ threshold }} trở xuống, nên nó gồm trọn vẹn một số ô. Cộng số điểm ảnh của các ô đó."},
]

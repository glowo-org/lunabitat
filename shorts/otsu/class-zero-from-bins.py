"""Count the low Otsu class from an equal-width channel histogram."""
from draw import canvas

KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
ALSO = ["histogram"]


def make(rng):
    while True:
        counts = [int(n) for n in rng.integers(1, 6, size=4)]
        last = int(rng.choice([1, 2]))
        low, high = sum(counts[:last + 1]), sum(counts[last + 1:])
        if low != high:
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
    assert p["low"] not in (p["high"], p["one_bin"])


def figures(p, lang):
    figure = canvas(220, 110)
    figure.segment((14, 78), (206, 78))
    for i, n in enumerate(p["counts"]):
        x, top = 35 + 50 * i, 78 - 9 * n
        figure.segment((x, 77), (x, top), color="blue", width=26)
        figure.label((x, top - 11), str(n))
        figure.label((x, 94), f"Bin {i}" if lang == "en" else f"Ô {i}")
    return {"hist": figure}


ASK = {
    "en": "![Red channel histogram. Counts in bins 0 to 3: {{ counts | join(', ') }}.](figure:hist)\n\nThe red channel histogram has four equal-width bins. At threshold {{ threshold }}, how many pixels does Otsu put in class 0?",
    "vi": "![Biểu đồ tần số của kênh đỏ. Số điểm ảnh từ ô 0 đến ô 3: {{ counts | join(', ') }}.](figure:hist)\n\nBiểu đồ của kênh đỏ có bốn ô rộng bằng nhau. Với ngưỡng {{ threshold }}, lớp 0 của Otsu có bao nhiêu điểm ảnh?",
}
ANSWER = "low"
SLIPS = [
    ("high", {"en": "Those are the pixels above the threshold, in class 1.", "vi": "Đó là các điểm ảnh lớn hơn ngưỡng, thuộc lớp 1."}),
    ("one_bin", {"en": "Class 0 also includes every bin to the left of the cutoff bin.", "vi": "Lớp 0 còn gồm tất cả các ô nằm trước ô chứa ngưỡng."}),
]
WHY = {
    "en": "The threshold is the last value in bin {{ last }}. Counts from bin 0 through bin {{ last }} all go into class 0.",
    "vi": "Ngưỡng trùng với giá trị cuối của ô {{ last }}. Mọi điểm ảnh từ ô 0 đến hết ô {{ last }} đều thuộc lớp 0.",
}

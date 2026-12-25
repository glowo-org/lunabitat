"""Compare the maximum and the median when one response is strong."""
KIND = "choice"
SECONDS = 15
SEED = "pooling/one-peak-two-rules"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["median-and-bilateral-filters"]


def make(rng):
    base = int(rng.integers(0, 5))
    peak = base + int(rng.integers(2, 6))
    tile = [base] * 8 + [peak]
    return {"base": base, "peak": peak, "answer": [max(tile), sorted(tile)[4]]}


def check(p):
    import numpy as np

    window = np.full((3, 3), p["base"])
    window[1, 1] = p["peak"]
    assert [np.max(window), np.median(window)] == p["answer"]
    assert p["answer"][0] != p["answer"][1]


ASK = {
    "en": "A $3 \\times 3$ window has one {{ peak }} in the centre and eight {{ base }}s around it. What do max pooling and the median (middle value after sorting) give, in that order?",
    "vi": "Cửa sổ $3 \\times 3$ có một ô {{ peak }} ở giữa và tám ô {{ base }} xung quanh. Max pooling và trung vị (giá trị đứng giữa sau khi sắp xếp) lần lượt cho bao nhiêu?",
}
RIGHT = "$({{ answer[0] }}, {{ answer[1] }})$"
WRONG = [
    ("$({{ base }}, {{ base }})$", {"en": "Max pooling keeps the peak even if it occurs only once.",
                                    "vi": "Max pooling giữ đỉnh, dù giá trị đó chỉ xuất hiện một lần."}),
    ("$({{ peak }}, {{ peak }})$", {"en": "{{ peak }} comes last in sorted order, so it does not give the median.",
                                    "vi": "Sau khi sắp xếp, {{ peak }} đứng cuối nên không phải trung vị."}),
]
WHY = {
    "en": "The largest value is {{ peak }}. The first eight sorted values are {{ base }}, so the fifth, the median, is {{ base }}.",
    "vi": "Giá trị lớn nhất là {{ peak }}. Tám ô đầu sau khi sắp xếp đều bằng {{ base }}, nên ô thứ năm, tức trung vị, bằng {{ base }}.",
}
HINTS = [
    {"en": "Sort the nine: where does {{ peak }} land?", "vi": "Sắp xếp chín số: {{ peak }} đứng ở đâu?"},
]

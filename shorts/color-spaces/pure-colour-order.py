"""Recover the luma order of three equal-strength pure colours."""
KIND = "choice"
SECONDS = 15
SEED = "luma/pure-colour-order"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    layout = rng.permutation(list("RGB")).tolist()
    level = int(rng.choice([50, 100, 150, 200, 250]))
    weights = {"R": 299, "G": 587, "B": 114}
    labels = dict(zip(layout, "ABC"))
    order = sorted(layout, key=lambda c: level * weights[c], reverse=True)
    show = lambda colors: " > ".join(labels[c] for c in colors)
    return {"level": level, "layout": layout, "right": show(order), "reverse": show(order[::-1]),
            "swap": show("GBR"), "red_first": show("RGB")}


def check(p):
    import numpy as np

    basis = np.eye(3)[["RGB".index(c) for c in p["layout"]]] * p["level"]
    gray = np.round(basis @ [0.299, 0.587, 0.114])
    order = " > ".join("ABC"[i] for i in np.argsort(-gray))
    assert order == p["right"] and order not in [p["reverse"], p["swap"], p["red_first"]]


ASK = {
    "en": "In spots A, B and C, the only nonzero channel is {{ layout | join(', ') }}, respectively. It is {{ level }} in every spot. Order them from brightest to darkest under BT.601 luma.",
    "vi": "Ở ba đốm A, B và C, kênh duy nhất khác 0 lần lượt là {{ layout | join(', ') }}. Kênh đó đều bằng {{ level }}. Xếp ba đốm từ sáng đến tối theo luma BT.601.",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ reverse }}", {"en": "That is the order from darkest to brightest.",
                       "vi": "Đó là thứ tự từ tối đến sáng."}),
    ("{{ swap }}", {"en": "Green is brightest, but red has a larger luma weight than blue.",
                    "vi": "Xanh lá sáng nhất, nhưng đỏ có trọng số luma cao hơn xanh dương."}),
    ("{{ red_first }}", {"en": "Red comes first in RGB storage, but green has the largest luma weight.",
                         "vi": "Đỏ đứng đầu trong thứ tự lưu RGB, nhưng xanh lá có trọng số luma lớn nhất."}),
]
WHY = {
    "en": "At equal channel values, green becomes brightest, red is in between, and blue is darkest.",
    "vi": "Khi giá trị kênh bằng nhau, xanh lá cho mức xám sáng nhất, đỏ đứng giữa, còn xanh dương tối nhất.",
}


HINTS = [
    {"en": "Only one weight matters per spot.", "vi": "Mỗi đốm chỉ cần xét một trọng số."},
]

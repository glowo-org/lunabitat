"""Keep both box axes when taking the largest coordinate gap for each pair."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    sizes = rng.choice([2, 3, 5, 6, 7], 2, replace=False).tolist()
    axis = int(rng.integers(3))
    sizes.insert(axis, 4)
    return {"shape": sizes, "axis": axis, "wrong": [i for i in range(3) if i != axis]}


def check(p):
    import numpy as np

    gaps = np.ones(p["shape"]) * np.arange(20, 24).reshape([4 if n == 4 else 1 for n in p["shape"]])
    good = [i for i in range(3) if (gaps.max(axis=i) == 23).all()]
    assert good == [p["axis"]]


ASK = {
    "en": "An array of shape `({{ shape | join(', ') }})` holds four coordinate gaps for each pair of boxes from two lists. To get the largest gap of each pair, along which axis do you take `max`, counting from 0?",
    "vi": "Mảng kích thước `({{ shape | join(', ') }})` chứa bốn độ chênh toạ độ cho mỗi cặp hộp lấy từ hai danh sách. Muốn có độ chênh lớn nhất của mỗi cặp thì lấy `max` theo trục nào, đếm từ 0?",
}
RIGHT = "`axis={{ axis }}`"
WRONG = [
    ("`axis={{ wrong[0] }}`", {"en": "This takes a maximum across boxes in one list, mixing different pairs.", "vi": "Cách này lấy giá trị lớn nhất qua các hộp trong một danh sách, làm lẫn các cặp."}),
    ("`axis={{ wrong[1] }}`", {"en": "This takes a maximum across boxes in the other list, mixing different pairs.", "vi": "Cách này lấy giá trị lớn nhất qua các hộp trong danh sách còn lại, làm lẫn các cặp."}),
]
WHY = {
    "en": "Axis {{ axis }} of `({{ shape | join(', ') }})` has length 4. Taking its maximum leaves one gap for every pair of boxes.",
    "vi": "Trục {{ axis }} của mảng `({{ shape | join(', ') }})` dài 4. Lấy giá trị lớn nhất theo trục đó thì mỗi cặp hộp còn một độ chênh.",
}
HINTS = [
    {"en": "After `max`, which axis should be gone?", "vi": "Sau `max`, trục nào phải biến mất?"},
]

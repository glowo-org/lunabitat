"""Keep both box axes when taking the largest coordinate gap for each pair."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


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
    "en": "The gaps between box coordinates are in an array of shape `({{ shape | join(', ') }})`. The axis of length 4 holds the four coordinate gaps for each pair. Which axis should `max` take, counting from 0?",
    "vi": "Mảng `({{ shape | join(', ') }})` chứa độ chênh giữa các tọa độ hộp. Trục dài 4 chứa bốn độ chênh của mỗi cặp hộp. Lấy `max` theo trục nào, đếm từ 0?",
}
RIGHT = "`axis={{ axis }}`"
WRONG = [
    ("`axis={{ wrong[0] }}`", {"en": "This takes a maximum across boxes in one list, mixing different pairs.", "vi": "Cách này lấy giá trị lớn nhất qua các hộp trong một danh sách, làm lẫn các cặp."}),
    ("`axis={{ wrong[1] }}`", {"en": "This takes a maximum across boxes in the other list, mixing different pairs.", "vi": "Cách này lấy giá trị lớn nhất qua các hộp trong danh sách còn lại, làm lẫn các cặp."}),
]
WHY = {
    "en": "Axis ({{ axis }} has length 4 in `{{ shape | join(', ') }})`. Taking its maximum leaves one gap for every pair of boxes.",
    "vi": "Trục ({{ axis }} của mảng `{{ shape | join(', ') }})` dài 4. Lấy giá trị lớn nhất theo trục đó thì mỗi cặp hộp còn một độ chênh.",
}
HINTS = [
    {"en": "After `max`, which axis should be gone?", "vi": "Sau `max`, trục nào phải biến mất?"},
]

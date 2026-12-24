"""Count how many entries receive a single nonzero broadcast offset."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    rows, cols = rng.choice([2, 3, 4, 5, 6, 7], 2, replace=False).tolist()
    axis = int(rng.integers(2))
    return {"h": rows, "w": cols, "offset": (rows, 1) if axis else (1, cols),
            "answer": (rows, cols)[axis], "other": (cols, rows)[axis]}


def check(p):
    import numpy as np

    offsets = np.zeros(p["offset"])
    offsets[0, 0] = 1
    result = np.zeros((p["h"], p["w"])) + offsets
    assert np.count_nonzero(result) == p["answer"]
    assert p["other"] not in (p["answer"], 1)


ASK = {
    "en": "Add a `({{ offset | join(', ') }})` array to a `({{ h }}, {{ w }})` image. The small array has a single 1 and all other entries are 0. How many pixels change?",
    "vi": "Cộng mảng `({{ offset | join(', ') }})` vào ảnh `({{ h }}, {{ w }})`. Mảng nhỏ có đúng một số 1, còn lại đều là 0. Bao nhiêu điểm ảnh đổi giá trị?",
}
ANSWER = "answer"
SLIPS = [
    ("other", {"en": "That repeats the 1 along the other axis. Look for the axis of length 1.", "vi": "Cách này lặp số 1 theo trục kia. Hãy tìm trục có độ dài 1."}),
]
WHY = {
    "en": "The 1 repeats along the axis of length 1. It adds 1 to all {{ answer }} pixels of its {% if offset[0] == 1 %}column{% else %}row{% endif %}.",
    "vi": "Số 1 lặp dọc theo trục có độ dài 1. Nó cộng thêm 1 vào cả {{ answer }} điểm ảnh trong {% if offset[0] == 1 %}cột{% else %}hàng{% endif %} chứa nó.",
}
HINTS = [
    {"en": "Which axis of the small array gets stretched?", "vi": "Trục nào của mảng nhỏ được kéo dài ra?"},
]

"""Gather a row of pixels in the order of the given indices."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    pixels = rng.choice(range(1, 10), 4, replace=False).tolist()
    while True:
        indices = rng.choice(4, 3, replace=False).tolist()
        ordered = sorted(indices)
        if indices != ordered and indices[::-1] != ordered:
            break
    return {"pixels": pixels, "indices": indices, "answer": [pixels[i] for i in indices],
            "sorted_pick": [pixels[i] for i in ordered], "reverse": [pixels[i] for i in indices[::-1]]}


def check(p):
    import numpy as np

    result = np.array(p["pixels"])[p["indices"]].tolist()
    assert result == p["answer"] and result not in (p["sorted_pick"], p["reverse"])


ASK = {
    "en": "A NumPy row of pixels is `a = {{ pixels }}`. What does `a[{{ indices }}]` return?",
    "vi": "Hàng điểm ảnh trong NumPy là `a = {{ pixels }}`. `a[{{ indices }}]` trả về gì?",
}
RIGHT = "`{{ answer }}`"
WRONG = [
    ("`{{ sorted_pick }}`", {"en": "That sorts the indices first. The gather follows the given order.", "vi": "Cách này sắp xếp các chỉ số trước. Phép lấy phần tử dùng đúng thứ tự đã cho."}),
    ("`{{ reverse }}`", {"en": "That reads the index list backwards. Start with index {{ indices[0] }}.", "vi": "Cách này đọc ngược danh sách chỉ số. Hãy bắt đầu với chỉ số {{ indices[0] }}."}),
]
WHY = {
    "en": "Read positions {{ indices | join(', ') }} in that order. Their values are {{ answer | join(', ') }}.",
    "vi": "Đọc lần lượt các vị trí {{ indices | join(', ') }}. Giá trị tương ứng là {{ answer | join(', ') }}.",
}
HINTS = [
    {"en": "What decides the order of the result?", "vi": "Cái gì quyết định thứ tự của kết quả?"},
]

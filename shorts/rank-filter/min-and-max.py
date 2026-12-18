"""Minimum and maximum filters on a mask are erosion and dilation."""
ALSO = ["morphology"]
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 6


def make(rng):
    return {"k": int(rng.choice([3, 5, 7])), "low": bool(rng.integers(2))}


def check(p):
    for window in ([0, 1, 1], [1, 1, 1], [0, 0, 0]):
        assert (min(window) if p["low"] else max(window)) == int(all(window) if p["low"] else any(window))


ASK = {
    "en": "On a mask of 0s and 1s, you replace every pixel by the {{ 'smallest' if low else 'largest' }} value in its ${{ k }} \\times {{ k }}$ window. What have you done?",
    "vi": "Trên một mask gồm 0 và 1, bạn thay mỗi điểm bằng giá trị {{ 'nhỏ nhất' if low else 'lớn nhất' }} trong cửa sổ ${{ k }} \\times {{ k }}$ của nó. Bạn vừa làm gì?",
}
E, D = {"en": "an erosion", "vi": "phép co (erosion)"}, {"en": "a dilation", "vi": "phép giãn (dilation)"}
RIGHT = {lang: "{% if low %}" + E[lang] + "{% else %}" + D[lang] + "{% endif %}" for lang in E}
WRONG = [
    ({lang: "{% if low %}" + D[lang] + "{% else %}" + E[lang] + "{% endif %}" for lang in E},
     {"en": "{% if low %}One 0 in the window is enough to give 0, so the 1s shrink.{% else %}One 1 in the window is enough to give 1, so the 1s grow.{% endif %}", "vi": "{% if low %}Chỉ một số 0 trong cửa sổ là đủ ra 0, nên vùng 1 nhỏ lại.{% else %}Chỉ một số 1 trong cửa sổ là đủ ra 1, nên vùng 1 nở ra.{% endif %}"}),
    ({"en": "{{ 'an opening' if low else 'a closing' }}", "vi": "{{ 'phép mở (opening)' if low else 'phép đóng (closing)' }}"}, {"en": "That takes two passes, one of each kind.", "vi": "Phép đó cần hai lượt, mỗi loại một lượt."}),
    ({"en": "a majority vote", "vi": "bỏ phiếu theo đa số"}, {"en": "That is the median of 0s and 1s.", "vi": "Đó là trung vị của các số 0 và 1."}),
]
WHY = {
    "en": "{% if low %}The smallest value is 1 only when all are 1: that is erosion.{% else %}The largest value is 1 as soon as one is 1: that is dilation.{% endif %} The same filter on a gray image is gray-scale morphology.",
    "vi": "{% if low %}Giá trị nhỏ nhất bằng 1 chỉ khi tất cả bằng 1: đó là phép co.{% else %}Giá trị lớn nhất bằng 1 ngay khi có một số 1: đó là phép giãn.{% endif %} Cũng bộ lọc đó trên ảnh xám là hình thái học ảnh xám.",
}
HINTS = [
    {"en": "Put the window at the border of an area of 1s, so that it holds both 0s and 1s. What is the {{ 'smallest' if low else 'largest' }} value?", "vi": "Đặt cửa sổ ở rìa một vùng số 1, sao cho nó có cả 0 và 1. Giá trị {{ 'nhỏ nhất' if low else 'lớn nhất' }} là gì?"},
    {"en": "So does the area of 1s grow or shrink? And which operation does that in a single pass?", "vi": "Vậy vùng số 1 nở ra hay nhỏ lại? Và phép nào làm điều đó chỉ trong một lượt?"},
]

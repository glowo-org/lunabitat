'Trade intensity between pure channels to nearly preserve luma.'
KIND = 'multi'
SECONDS = 25
SEED = 'luma/same-grey-different-rgb'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    base = [int(rng.choice([60, 80, 100, 120, 140, 160]))] * 3
    r, g, b = base
    sign = int(rng.choice([-1, 1]))
    k = int(rng.choice([1, 2, 3]))
    d = 10 * sign
    candidates = [
        [r + 2 * sign * k, g - sign * k, b],
        [r, g + sign * k, b - 5 * sign * k],
        [r + d, g - d, b],
        [r + d, g, b - d],
    ]
    values = [(299 * x + 587 * y + 114 * z + 500) // 1000 for x, y, z in candidates]
    return {"base": base, "right": [rgb for rgb, y in zip(candidates, values) if y == r],
            "wrong": [rgb for rgb, y in zip(candidates, values) if y != r],
            "values": [y for y in values if y != r]}


def check(p):
    import numpy as np

    values = np.floor(np.array([*p["right"], *p["wrong"]]) @ [0.299, 0.587, 0.114] + 0.5)
    assert values.tolist() == [p["base"][0], p["base"][0], *p["values"]]
    assert all(v != p["base"][0] for v in p["values"])


ASK = {
    'en': 'Which RGB pixels have the same rounded BT.601 gray value as $({{ base | join(", ") }})$? Round to the nearest integer. Tick all.',
    'vi': 'Những điểm ảnh RGB nào cho cùng mức xám BT.601 với $({{ base | join(", ") }})$ sau khi làm tròn đến số nguyên gần nhất? Chọn tất cả.',
}
RIGHT = ["$({{ right[0] | join(', ') }})$", "$({{ right[1] | join(', ') }})$"]
WRONG = [
    ("$({{ wrong[%d] | join(', ') }})$" % i,
     {"en": "Equal channel changes have unequal luma effects. This pixel rounds to {{ values[%d] }}." % i,
      "vi": "Hai kênh đổi cùng một lượng nhưng ảnh hưởng khác nhau. Điểm ảnh này cho mức xám làm tròn là {{ values[%d] }}." % i})
    for i in range(2)
]
WHY = {
    'en': 'Red weighs about half as much as green, and blue about one fifth. The two matches trade those contributions closely enough to preserve the rounded value.',
    'vi': 'Trọng số đỏ xấp xỉ nửa trọng số xanh lá, còn xanh dương xấp xỉ một phần năm. Ở hai đáp án đúng, phần tăng và phần giảm gần bằng nhau nên kết quả làm tròn giữ nguyên.',
}

HINTS = [
    {'en': 'How much luma does each change add or remove?', 'vi': 'Mỗi thay đổi thêm hoặc bớt bao nhiêu luma?'},
]

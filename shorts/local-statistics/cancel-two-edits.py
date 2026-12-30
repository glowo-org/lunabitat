"""Locate changed means when two edits can cancel in the same window."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

CASES = [
    (1, 3, (1, 2)), (1, 3, (0, 1)), (1, 3, (2, 3)),
    (2, 3, (1, 3)), (2, 4, (2, 4)), (2, 4, (1, 5)),
]


def make(rng):
    up, down, centres = CASES[int(rng.integers(len(CASES)))]
    if rng.integers(2):
        up, down = 6 - up, 6 - down
        centres = (6 - centres[1], 6 - centres[0])
    amount = int(rng.integers(1, 4))
    rising = [c for c in range(7) if abs(c - up) <= 1 < abs(c - down)]
    keys = {"none": [], "first": [centres[0]], "second": [centres[1]], "both": list(centres)}
    found = [c for c in centres if c in rising]
    right, = [tag for tag in keys if keys[tag] == found]
    wrong = [tag for tag in keys if tag != right]
    errors = []
    for tag in wrong:
        c = min(set(keys[tag]) ^ set(found))
        if c in rising:
            reason = "up"
        elif abs(c - up) <= 1:
            reason = "cancel"
        elif abs(c - down) <= 1:
            reason = "down"
        else:
            reason = "neither"
        errors.append({"column": c, "reason": reason})
    return {"up": up, "down": down, "centres": list(centres), "rising": rising, "found": found,
            "amount": amount, "right": right, "wrong": wrong, "errors": errors}


def check(p):
    from fractions import Fraction

    deltas = [0] * 7
    deltas[p["up"]], deltas[p["down"]] = p["amount"], -p["amount"]
    deltas = [0] + deltas + [0]
    changes = [Fraction(sum(deltas[i:i + 3]), 2 if i in (0, 6) else 3) for i in range(7)]
    assert [i for i, amount in enumerate(changes) if amount > 0] == p["rising"]
    assert [i for i in p["centres"] if changes[i] > 0] == p["found"]


ASK = {
    "en": "In a row of 7 pixels, only column {{ up }} rises by {{ amount }} and column {{ down }} falls by the same amount. After a radius-1 box filter, which outputs rise among columns {{ centres | join(' and ') }}? Count from 0.",
    "vi": "Một hàng có 7 điểm ảnh. Chỉ cột {{ up }} tăng {{ amount }} và cột {{ down }} giảm cùng lượng đó. Sau khi lọc hộp bán kính 1, cột nào trong hai cột {{ centres | join(' và ') }} có giá trị tăng? Đếm từ 0.",
}
OPTION_EN = "{% if TAG == 'both' %}Both columns{% elif TAG == 'none' %}Neither column{% else %}Only column {{ centres[0 if TAG == 'first' else 1] }}{% endif %}"
OPTION_VI = "{% if TAG == 'both' %}Cả hai cột{% elif TAG == 'none' %}Không cột nào{% else %}Chỉ cột {{ centres[0 if TAG == 'first' else 1] }}{% endif %}"
SLIP_EN = "The window at column {{ ERR.column }} {% if ERR.reason == 'up' %}contains the increase alone{% elif ERR.reason == 'cancel' %}contains both edits, which cancel{% elif ERR.reason == 'down' %}contains the decrease alone{% else %}contains neither edit{% endif %}."
SLIP_VI = "Cửa sổ tại cột {{ ERR.column }} {% if ERR.reason == 'up' %}chỉ chứa điểm tăng{% elif ERR.reason == 'cancel' %}chứa cả hai điểm đã đổi nên hai thay đổi triệt tiêu nhau{% elif ERR.reason == 'down' %}chỉ chứa điểm giảm{% else %}không chứa điểm nào đã đổi{% endif %}."
RIGHT = {"en": OPTION_EN.replace("TAG", "right"), "vi": OPTION_VI.replace("TAG", "right")}
WRONG = [
    ({"en": OPTION_EN.replace("TAG", f"wrong[{i}]"), "vi": OPTION_VI.replace("TAG", f"wrong[{i}]")},
     {"en": SLIP_EN.replace("ERR", f"errors[{i}]"), "vi": SLIP_VI.replace("ERR", f"errors[{i}]")})
    for i in range(3)
]
WHY = {
    "en": "The value rises only in windows that include the increase alone, at columns {{ rising | join(', ') }}. {% if found %}Of those, the question lists {{ found | join(' and ') }}.{% else %}The question lists none of those columns.{% endif %}",
    "vi": "Giá trị chỉ tăng ở cửa sổ có điểm tăng mà không có điểm giảm, tại các cột {{ rising | join(', ') }}. {% if found %}Trong hai cột đang xét có {{ found | join(' và ') }}.{% else %}Cả hai cột đang xét đều nằm ngoài nhóm này.{% endif %}",
}
HINTS = [
    {"en": "Which edit or edits fall in each window?", "vi": "Mỗi cửa sổ chứa những điểm nào đã đổi?"},
]

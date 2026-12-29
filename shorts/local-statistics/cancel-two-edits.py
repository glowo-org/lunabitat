"""Locate a changed mean when two edits cancel only in the shared window."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    middle = int(rng.integers(2, 5))
    left = bool(rng.integers(2))
    up, down = (middle - 1, middle + 1) if left else (middle + 1, middle - 1)
    return {"up": up, "down": down, "centres": sorted([up, middle]), "right": up, "other": middle,
            "amount": int(rng.integers(1, 4))}


def check(p):
    import numpy as np

    delta = np.zeros(7)
    delta[p["up"]], delta[p["down"]] = p["amount"], -p["amount"]
    changes = {c: delta[c - 1:c + 2].mean() for c in p["centres"]}
    assert changes[p["right"]] > 0 and changes[p["other"]] == 0


ASK = {
    "en": "In a row of 7 pixels, the value at column {{ up }} rises by {{ amount }}. The value at column {{ down }} falls by the same amount. After a radius-1 box filter, which outputs rise among columns {{ centres | join(\" and \") }}? Count from 0.",
    "vi": "Trong một hàng 7 điểm ảnh, giá trị ở cột {{ up }} tăng {{ amount }}, còn ở cột {{ down }} giảm cùng lượng đó. Sau khi lọc hộp bán kính 1, cột nào trong hai cột {{ centres | join(\" và \") }} có giá trị tăng? Đếm từ 0.",
}
RIGHT = {"en": "Only column {{ right }}", "vi": "Chỉ cột {{ right }}"}
WRONG = [
    ({"en": "Only column {{ other }}", "vi": "Chỉ cột {{ other }}"},
     {"en": "The window at {{ other }} contains both edits, which cancel.", "vi": "Cửa sổ tại cột {{ other }} chứa cả hai thay đổi, nên chúng triệt tiêu nhau."}),
    ({"en": "Both columns", "vi": "Cả hai cột"},
     {"en": "Seeing the increase is not enough when the same window also sees the equal decrease.", "vi": "Cửa sổ chứa điểm tăng mà cũng chứa điểm giảm cùng một lượng thì giá trị trung bình không đổi."}),
    ({"en": "Neither column", "vi": "Không cột nào"},
     {"en": "Cancellation needs both edits in the same window. The window centred at {{ right }} sees only the increase.", "vi": "Hai thay đổi chỉ triệt tiêu khi cùng nằm trong một cửa sổ. Cửa sổ tại cột {{ right }} chỉ chứa điểm tăng."}),
]
WHY = {
    "en": "The window at {{ right }} includes only the increase. The window at {{ other }} includes both, so its sum stays the same.",
    "vi": "Cửa sổ tại cột {{ right }} chỉ chứa điểm có giá trị tăng. Cửa sổ tại cột {{ other }} chứa cả hai điểm đã đổi, nên tổng không đổi.",
}

HINTS = [
    {"en": "Which columns does each window cover?", "vi": "Mỗi cửa sổ phủ những cột nào?"},
    {"en": "Opposite changes in the same sum.", "vi": "Hai thay đổi trái dấu trong cùng một tổng."},
]

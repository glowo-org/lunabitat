"""Identify rows skipped when the stride is larger than a window."""
KIND = "multi"
SECONDS = 20
SEED = "sliding-windows/rows-between-windows"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    k = int(rng.integers(2, 5))
    gap = int(rng.integers(2, 5))
    s = k + gap
    candidates = sorted(rng.choice(range(k, s), 2, replace=False).tolist()) + [k - 1, s]
    h = k + s
    good = [y for y in candidates if y % s >= k]
    bad = [y for y in candidates if y % s < k]
    return {"k": k, "s": s, "h": h, "good": good, "bad": bad, "last": h - 1}


def check(p):
    rows = list(range(p["h"]))
    covered = {y for i in range(0, p["h"] - p["k"] + 1, p["s"]) for y in rows[i:i + p["k"]]}
    assert covered.issuperset(p["bad"]) and covered.isdisjoint(p["good"])


ASK = {
    "en": "An image has {{ h }} rows. Windows are {{ k }} rows high and start at rows 0 and {{ s }}. Of the four rows below, which are in neither window? Tick all.",
    "vi": "Ảnh có {{ h }} hàng. Cửa sổ cao {{ k }} hàng, bắt đầu ở hàng 0 và hàng {{ s }}. Trong bốn hàng dưới đây, những hàng nào nằm ngoài cả hai cửa sổ? Chọn tất cả.",
}
RIGHT = ["`{{ good[0] }}`", "`{{ good[1] }}`"]
WRONG = [
    ("`{{ bad[0] }}`", {"en": "That is the last row of the first window, so it still counts.", "vi": "Đó là hàng cuối của cửa sổ đầu tiên, nên vẫn nằm trong cửa sổ."}),
    ("`{{ bad[1] }}`", {"en": "That is the first row of the second window, so it counts.", "vi": "Đó là hàng đầu của cửa sổ thứ hai, nên nằm trong cửa sổ."}),
]
WHY = {
    "en": "The first window covers rows 0 to {{ k - 1 }}, and the second {{ s }} to {{ last }}. {% if s - k > 2 %}So every row from {{ k }} to {{ s - 1 }} is in neither. Only {{ good | sort | join(' and ') }} are among the options.{% else %}So rows {{ good | sort | join(' and ') }} are in neither.{% endif %}",
    "vi": "Cửa sổ đầu phủ hàng 0 đến {{ k - 1 }}, cửa sổ sau phủ hàng {{ s }} đến {{ last }}. {% if s - k > 2 %}Vậy mọi hàng từ {{ k }} đến {{ s - 1 }} đều nằm ngoài cả hai. Trong số đó, các lựa chọn chỉ có hàng {{ good | sort | join(' và ') }}.{% else %}Vậy hàng {{ good | sort | join(' và ') }} nằm ngoài cả hai.{% endif %}",
}
HINTS = [
    {"en": "Where does each window end?", "vi": "Mỗi cửa sổ kết thúc ở hàng nào?"},
]

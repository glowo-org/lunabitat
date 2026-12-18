"""What a higher IoU threshold does to the boxes kept."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 12


def make(rng):
    low, high = float(rng.choice([0.3, 0.4, 0.5])), float(rng.choice([0.7, 0.8]))
    up = bool(rng.integers(2))
    return {"a": low if up else high, "b": high if up else low, "up": up}


def check(p):
    # two boxes with IoU 0.6: how many stay
    stay = lambda t: 2 if 0.6 <= t else 1  # noqa: E731
    assert (stay(p["b"]) > stay(p["a"])) == p["up"]


ASK = {
    "en": "You change the IoU threshold of NMS from {{ a }} to {{ b }}. What do you expect to see?",
    "vi": "Bạn đổi ngưỡng IoU của NMS từ {{ a }} thành {{ b }}. Bạn sẽ thấy gì?",
}
MORE = {"en": "more duplicate boxes on the same object", "vi": "nhiều hộp trùng hơn trên cùng một vật"}
FEWER = {"en": "fewer boxes, and close neighbours lost", "vi": "ít hộp hơn, và mất các vật đứng sát nhau"}
RIGHT = {lang: "{% if up %}" + MORE[lang] + "{% else %}" + FEWER[lang] + "{% endif %}" for lang in MORE}
WRONG = [
    ({lang: "{% if up %}" + FEWER[lang] + "{% else %}" + MORE[lang] + "{% endif %}" for lang in MORE},
     {"en": "The other way: a box goes only when its IoU is above the threshold.", "vi": "Ngược lại: một hộp chỉ bị loại khi IoU của nó vượt ngưỡng."}),
    ({"en": "more of the low-score boxes that stand alone", "vi": "nhiều hộp điểm thấp đứng riêng hơn"}, {"en": "A box that stands alone is always kept, whatever the IoU threshold. Low scores are cut by another threshold.", "vi": "Hộp đứng một mình luôn được giữ, dù ngưỡng IoU là bao nhiêu. Điểm thấp bị cắt bởi một ngưỡng khác."}),
    ({"en": "the same boxes, with new scores", "vi": "vẫn các hộp đó, với điểm mới"}, {"en": "NMS never changes a score. It only keeps or removes.", "vi": "NMS không bao giờ đổi điểm. Nó chỉ giữ hoặc bỏ."}),
]
WHY = {
    "en": "The threshold says how much overlap is allowed. {% if up %}Allow more, and near-copies of a kept box survive.{% else %}Allow less, and a real object next to another one is taken for a copy.{% endif %}",
    "vi": "Ngưỡng cho biết được phép chồng nhau bao nhiêu. {% if up %}Cho phép nhiều hơn thì các bản gần trùng với hộp đã giữ sống sót.{% else %}Cho phép ít hơn thì một vật thật đứng cạnh vật khác bị coi là bản trùng.{% endif %}",
}
HINTS = [
    {"en": "What does NMS do with a box whose IoU with a kept box is above the threshold?", "vi": "NMS làm gì với một hộp có IoU với một hộp đã giữ cao hơn ngưỡng?"},
    {"en": "Take two boxes with IoU 0.6. What happens to the weaker one at threshold {{ a }}, and what at {{ b }}?", "vi": "Lấy hai hộp có IoU 0.6. Hộp yếu hơn sẽ thế nào với ngưỡng {{ a }}, và thế nào với ngưỡng {{ b }}?"},
]

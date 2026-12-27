"""Infer the range of an IoU from two NMS runs."""
KIND = "choice"
SECONDS = 24
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

LOW_OPEN = {"en": "{{ low }} < IoU ≤ {{ high }}", "vi": "{{ low }} < IoU ≤ {{ high }}"}
HIGH_OPEN = {"en": "{{ low }} ≤ IoU < {{ high }}", "vi": "{{ low }} ≤ IoU < {{ high }}"}
BOTH_OPEN = {"en": "{{ low }} < IoU < {{ high }}", "vi": "{{ low }} < IoU < {{ high }}"}


def make(rng):
    low = int(rng.integers(2, 7))
    high = low + int(rng.integers(1, 4))
    possible = [i for i in range(101) if i > 10 * low and i <= 10 * high]
    candidates = {
        "low_open": range(10 * low + 1, 10 * high + 1),
        "high_open": range(10 * low, 10 * high),
        "both_open": range(10 * low + 1, 10 * high),
    }
    right, = [name for name, values in candidates.items() if list(values) == possible]
    return {"low": low / 10, "high": high / 10, "right": right}


def check(p):
    from fractions import Fraction

    low, high = Fraction(str(p["low"])), Fraction(str(p["high"]))
    # These IoUs can be realised by a box entirely inside a unit box.
    cases = [Fraction(i, 100) for i in range(101)]

    def keeps_b(iou, t):
        # A is first. Keep B unless A removes it.
        left = ["B"]
        if iou > t:
            left.remove("B")
        return "B" in left

    possible = {v for v in cases if not keeps_b(v, low) and keeps_b(v, high)}
    # At the lower threshold equality would keep B, which the report rules out.
    assert low not in possible
    # At the upper threshold equality keeps B, so excluding it loses a possible result.
    assert high in possible
    claims = {"low_open": {v for v in cases if low < v <= high},
              "high_open": {v for v in cases if low <= v < high},
              "both_open": {v for v in cases if low < v < high}}
    assert [name for name in claims if claims[name] == possible] == [p["right"]]


ASK = {
    "en": "NMS removes a box only when its IoU is above the threshold. Of two boxes, the one with the lower score is removed at {{ low }} but kept at {{ high }}. Somebody concludes: “Their IoU is below {{ high }}.” What range do the two runs show?",
    "vi": "NMS chỉ loại một hộp khi IoU lớn hơn ngưỡng. Chạy hai lần trên cùng hai hộp: hộp điểm thấp bị loại ở ngưỡng {{ low }} nhưng được giữ ở {{ high }}. Có người kết luận: “IoU của hai hộp nhỏ hơn {{ high }}.” Hai lần chạy cho biết IoU nằm trong khoảng nào?",
}
RIGHT = {lang: "{% if right == 'low_open' %}" + LOW_OPEN[lang] + "{% endif %}" for lang in LOW_OPEN}
WRONG = [
    (HIGH_OPEN, {"en": "You included equality where the box was removed and excluded it where the box was kept.",
                 "vi": "Bạn cho phép bằng ngưỡng ở lần hộp bị loại, nhưng lại bỏ dấu bằng ở lần hộp được giữ."}),
    (BOTH_OPEN, {"en": "A box also stays when its IoU equals the threshold, so {{ high }} itself belongs in the range.",
                 "vi": "Hộp điểm thấp vẫn được giữ khi IoU bằng ngưỡng, nên phải tính cả {{ high }}."}),
]
WHY = {
    "en": "Removal at {{ low }} means IoU is strictly above {{ low }}. Survival at {{ high }} means it is at most {{ high }}.",
    "vi": "Bị loại ở {{ low }} nghĩa là IoU phải lớn hơn {{ low }}. Được giữ ở {{ high }} nghĩa là IoU không vượt quá {{ high }}.",
}
HINTS = [
    {"en": "Removed or kept: what does each say about IoU?", "vi": "Bị loại hay được giữ: mỗi kết quả nói gì về IoU?"},
    {"en": "IoU equal to the threshold: what happens?", "vi": "IoU đúng bằng ngưỡng thì chuyện gì xảy ra?"},
]

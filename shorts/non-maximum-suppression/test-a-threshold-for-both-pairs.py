"""Choose a threshold that lets the second box suppress a third."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    m = int(rng.integers(4, 7))
    d = int(rng.integers(1, 3))
    removed_by_a = bool(rng.integers(2))
    if removed_by_a:
        ab, ac, bc = m - 2, m, m - 1
        low, right, third = ab - 1, m - 1, m
        lower, upper = ab, ac
    else:
        ab, ac, bc = m, m - 2, m + d
        low = ac
        right = m + (d - 1) * int(rng.integers(2))
        third = bc if rng.integers(2) else ac - 1
        lower, upper = ab, bc
    return {"ab": ab / 10, "ac": ac / 10, "bc": bc / 10,
            "right": right / 10, "low": low / 10, "third": third / 10,
            "lower": lower / 10, "upper": upper / 10,
            "who": "A" if removed_by_a else "B"}


def check(p):
    iou = {"AB": p["ab"], "AC": p["ac"], "BC": p["bc"]}
    good = []
    for threshold in (p["low"], p["right"], p["third"]):
        kept = []
        for box in "ABC":
            if all(iou[a + box] <= threshold for a in kept):
                kept.append(box)
        if kept == ["A", "B"]:
            good.append(threshold)
    assert good == [p["right"]]


ASK = {
    "en": "Boxes A, B, C have scores in decreasing order. IoUs: A–B {{ ab }}, A–C {{ ac }}, B–C {{ bc }}. Which of these NMS thresholds keeps A and B but removes C? Equality with the threshold lets a box stay.",
    "vi": "Ba hộp A, B, C có điểm theo thứ tự giảm dần. IoU: A–B {{ ab }}, A–C {{ ac }}, B–C {{ bc }}. Trong các ngưỡng NMS dưới đây, ngưỡng nào giữ A và B nhưng loại C? Nếu IoU bằng ngưỡng, hộp đang xét được giữ qua lần so đó.",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ low }}", {"en": "This overlap limit is too low for B to survive A.", "vi": "Ngưỡng này quá thấp để B qua được lượt so với A."}),
    ("{{ third }}", {"en": "{% if third < low %}A removes both B and C at this threshold.{% else %}C survives the comparisons with both A and B at this threshold.{% endif %}", "vi": "{% if third < low %}Ở ngưỡng này A loại cả B và C.{% else %}Ở ngưỡng này C qua được cả hai lần so với A và B.{% endif %}"}),
]
WHY = {
    "en": "At {{ lower }}, B starts to survive A. Below {{ upper }}, {{ who }} can still remove C. The working interval is $[{{ lower }}, {{ upper }})$, and only {{ right }} is offered there.",
    "vi": "Từ {{ lower }}, B qua được lượt so với A. Dưới {{ upper }}, {{ who }} vẫn loại được C. Khoảng đúng là $[{{ lower }}, {{ upper }})$, trong đó chỉ có phương án {{ right }}.",
}


HINTS = [
    {"en": "The order of the IoU checks.", "vi": "Thứ tự các lần so IoU."},
    {"en": "Which kept boxes can still remove C?", "vi": "Những hộp nào được giữ và còn có thể loại C?"},
]

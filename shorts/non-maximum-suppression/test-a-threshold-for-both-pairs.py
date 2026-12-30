"""Choose a threshold that lets the second box suppress a third."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    m = int(rng.integers(4, 7))
    d = int(rng.integers(1, 3))
    ab, ac, bc = m, m - 2, m + d
    candidates = [m - 1, m, m + d]
    right = next(t for t in candidates if ac <= t and ab <= t < bc)
    return {"ab": ab / 10, "ac": ac / 10, "bc": bc / 10,
            "right": right / 10, "low": candidates[0] / 10, "high": candidates[2] / 10}


def check(p):
    iou = {"AB": p["ab"], "AC": p["ac"], "BC": p["bc"]}
    good = []
    for threshold in (p["low"], p["right"], p["high"]):
        kept = []
        for box in "ABC":
            if all(iou[a + box] <= threshold for a in kept):
                kept.append(box)
        if kept == ["A", "B"]:
            good.append(threshold)
    assert good == [p["right"]]


ASK = {
    "en": "Scores fall from A to B to C. IoUs: A–B {{ ab }}, A–C {{ ac }}, B–C {{ bc }}. Which NMS threshold keeps A and B but removes C? A box at exactly the threshold survives that comparison.",
    "vi": "Điểm giảm dần từ A đến B rồi C. IoU: A–B {{ ab }}, A–C {{ ac }}, B–C {{ bc }}. Ngưỡng NMS nào giữ A và B nhưng loại C? Nếu IoU đúng bằng ngưỡng thì hộp đang xét không bị loại trong lần so đó.",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ low }}", {"en": "At this threshold A removes B, so B cannot remove C.", "vi": "Ở ngưỡng này A loại B, nên B không thể loại C."}),
    ("{{ high }}", {"en": "At this threshold the B–C overlap is allowed, so C stays.", "vi": "Ở ngưỡng này độ chồng lấn giữa B và C được chấp nhận, nên C vẫn được giữ."}),
]
WHY = {
    "en": "At {{ right }}, A lets both other boxes through. Then B removes C because {{ bc }} is above the threshold.",
    "vi": "Ở ngưỡng {{ right }}, A không loại hộp nào trong hai hộp kia. Sau đó B loại C vì {{ bc }} vượt ngưỡng.",
}


HINTS = [
    {"en": "The order of the IoU checks.", "vi": "Thứ tự các lần so IoU."},
    {"en": "Does C face a second comparison?", "vi": "C có được đem so lần thứ hai không?"},
]

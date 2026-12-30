"""Predict what changing the threshold does to one pair."""
KIND = "choice"
SECONDS = 15
SEED = "nms/raise-the-threshold"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    iou = int(rng.integers(3, 8))
    order = [-1, 1] if rng.integers(2) else [1, -1]
    keeps = ["A, B" if d > 0 else "A" for d in order]
    return {"iou": iou / 10, "ts": [(iou + d) / 10 for d in order], "keeps": " → ".join(keeps),
            "reverse": " → ".join(keeps[::-1])}


def check(p):
    def kept(t):
        scores = [("A", 0.9), ("B", 0.6)]
        best = max(scores, key=lambda item: item[1])
        rest = [b for b, _ in scores if b != best[0] and p["iou"] <= t]
        return ", ".join([best[0], *rest])

    right = " → ".join(map(kept, p["ts"]))
    assert right == p["keeps"] and right != p["reverse"]


ASK = {
    "en": "A scores 0.9, B scores 0.6, and their IoU is {{ iou }}. Run NMS with threshold {{ ts[0] }}, then on the same pair with {{ ts[1] }}. Which boxes stay in the first run and in the second?",
    "vi": "Hộp A được 0.9 điểm, hộp B được 0.6 điểm, IoU giữa chúng là {{ iou }}. Chạy NMS với ngưỡng {{ ts[0] }}, rồi chạy lại trên cùng cặp hộp với ngưỡng {{ ts[1] }}. Mỗi lần giữ những hộp nào?",
}
RIGHT = "{{ keeps }}"
WRONG = [
    ("{{ reverse }}", {"en": "B survives at the higher threshold, where more overlap is allowed.", "vi": "B được giữ ở ngưỡng cao hơn, khi NMS cho phép chồng lấn nhiều hơn."}),
    ("A → A", {"en": "At the higher threshold the overlap is small enough for B to stay.", "vi": "Ở ngưỡng cao hơn, độ chồng lấn đủ nhỏ để B được giữ."}),
    ("A, B → A, B", {"en": "At the lower threshold A suppresses B.", "vi": "Ở ngưỡng thấp hơn, A loại B."}),
]
WHY = {
    "en": "A stays in both runs because it has the higher score. B is removed only in the run whose threshold is below {{ iou }}.",
    "vi": "A có điểm cao hơn nên được giữ ở cả hai lần. B chỉ bị loại ở lần chạy có ngưỡng thấp hơn {{ iou }}.",
}


HINTS = [
    {"en": "How much overlap does each threshold allow?", "vi": "Mỗi ngưỡng cho phép chồng lấn đến mức nào?"},
]

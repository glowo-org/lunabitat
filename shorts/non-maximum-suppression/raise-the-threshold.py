"""Predict what changing the threshold does to one pair."""
KIND = "choice"
SECONDS = 15
SEED = "nms/raise-the-threshold"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    iou = int(rng.integers(3, 7))
    offsets = rng.choice([-2, -1, 1, 2], size=2, replace=False).tolist()
    allowed = [delta > 0 for delta in offsets]
    return {"iou": iou / 10, "ts": [(iou + delta) / 10 for delta in offsets],
            "allowed": allowed}


def check(p):
    def kept(t):
        scores = [("A", 0.9), ("B", 0.6)]
        best = max(scores, key=lambda item: item[1])
        rest = [b for b, _ in scores if b != best[0] and p["iou"] <= t]
        return ", ".join([best[0], *rest])

    runs = [kept(t) for t in p["ts"]]
    assert runs == ["A, B" if stay else "A" for stay in p["allowed"]]


ASK = {
    "en": "Box A scores 0.9 and box B scores 0.6. Their IoU is {{ iou }}. Run NMS with threshold {{ ts[0] }}, then on the same pair with {{ ts[1] }}. Which boxes stay in the first run and in the second?",
    "vi": "Hộp A được 0.9 điểm, hộp B được 0.6 điểm, IoU giữa chúng là {{ iou }}. Chạy NMS với ngưỡng {{ ts[0] }}, rồi chạy lại trên cùng cặp hộp với ngưỡng {{ ts[1] }}. Mỗi lần giữ những hộp nào?",
}
def outcome(first, second):
    return "{{ 'A, B' if " + first + " else 'A' }} → {{ 'A, B' if " + second + " else 'A' }}"


RIGHT = outcome("allowed[0]", "allowed[1]")
WRONG = [
    (outcome("not allowed[0]", "allowed[1]"),
     {"en": "Look again at B's overlap with A in the first run.", "vi": "Xét lại IoU giữa B và A ở lần chạy đầu."}),
    (outcome("allowed[0]", "not allowed[1]"),
     {"en": "Look again at B's overlap with A in the second run.", "vi": "Xét lại IoU giữa B và A ở lần chạy thứ hai."}),
    (outcome("not allowed[0]", "not allowed[1]"),
     {"en": "The two decisions for B are both reversed. Compare the overlap with each threshold separately.",
      "vi": "Cả hai quyết định về B đều bị đảo ngược. So IoU với từng ngưỡng riêng."}),
]
WHY = {
    "en": "A stays in both runs because it has the higher score. B is removed whenever the threshold is below {{ iou }}.",
    "vi": "A có điểm cao hơn nên được giữ ở cả hai lần. B bị loại mỗi khi ngưỡng thấp hơn {{ iou }}.",
}
HINTS = [
    {"en": "How much overlap does each threshold allow?", "vi": "Mỗi ngưỡng cho phép chồng lấn đến mức nào?"},
]

"""A real object removed by NMS in a crowd."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 6


def make(rng):
    t = float(rng.choice([0.4, 0.5, 0.6]))
    return {"t": t, "iou": round(t + float(rng.choice([0.1, 0.2])), 1)}


def check(p):
    assert p["iou"] > p["t"]


ASK = {
    "en": "Two people hug. The detector finds both, one correct box each, and the boxes have IoU {{ iou }}. What comes out of NMS with threshold {{ t }}?",
    "vi": "Hai người ôm nhau. Mô hình phát hiện được cả hai, mỗi người một hộp đúng, và hai hộp có IoU {{ iou }}. NMS với ngưỡng {{ t }} cho ra gì?",
}
RIGHT = {"en": "one person, the one with the higher score", "vi": "một người, người có điểm cao hơn"}
WRONG = [
    ({"en": "both people", "vi": "cả hai người"}, {"en": "NMS does not know that they are two people. It only sees the overlap.", "vi": "NMS không biết đó là hai người. Nó chỉ thấy phần chồng nhau."}),
    ({"en": "one box around both", "vi": "một hộp bao cả hai"}, {"en": "NMS never merges boxes. It keeps some and drops the others.", "vi": "NMS không bao giờ gộp hộp. Nó giữ một số và bỏ số còn lại."}),
    ({"en": "nobody", "vi": "không ai cả"}, {"en": "The best box is always kept.", "vi": "Hộp tốt nhất luôn được giữ."}),
]
WHY = {
    "en": "${{ iou }} > {{ t }}$, so the weaker box is taken for a copy. In crowds a fixed threshold loses people or keeps duplicates.",
    "vi": "${{ iou }} > {{ t }}$, nên hộp yếu hơn bị coi là bản trùng. Trong đám đông, ngưỡng cố định sẽ làm mất người hoặc để lại hộp trùng.",
}
HINTS = [
    {"en": "What does NMS know about the two boxes? Does it know that they show two people?", "vi": "NMS biết gì về hai hộp đó? Nó có biết đó là hai người không?"},
    {"en": "Compare the IoU {{ iou }} with the threshold {{ t }}. What does NMS then do with the box that has the lower score?", "vi": "So IoU {{ iou }} với ngưỡng {{ t }}. Khi đó NMS làm gì với hộp có điểm thấp hơn?"},
]

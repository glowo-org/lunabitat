"""Compute the macro IoU with both a missed class and an absent class."""
KIND = "number"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    seen, missed, perfect, absent = rng.permutation(list("ABCD")).tolist()
    mistakes = int(rng.integers(1, 4))
    truth = [seen] * (4 - mistakes) + [missed] * mistakes + [perfect]
    pred = [seen] * 4 + [perfect]
    order = rng.permutation(5).tolist()
    truth, pred = [[line[i] for i in order] for line in (truth, pred)]
    matches = 4 - mistakes
    scores = [matches / 4, 0, 1, 1]
    return {"truth": truth, "pred": pred, "seen": seen, "missed": missed, "perfect": perfect, "absent": absent,
            "matches": matches, "mean": sum(scores) / 4, "zero": sum(scores[:3]) / 4, "omit": sum(scores[:3]) / 3,
            "accuracy": sum(a == b for a, b in zip(truth, pred)) / len(truth)}


def check(p):
    from statistics import mean

    scores = {}
    for label in "ABCD":
        gt = {i for i, c in enumerate(p["truth"]) if c == label}
        pred = {i for i, c in enumerate(p["pred"]) if c == label}
        union = gt | pred
        scores[label] = len(gt & pred) / len(union) if union else 1
    assert mean(scores.values()) == p["mean"]
    assert scores[p["seen"]] == p["matches"] / 4 and scores[p["missed"]] == 0
    assert scores[p["perfect"]] == scores[p["absent"]] == 1


ASK = {
    "en": "Four classes: A, B, C, D. True labels: {{ truth | join(' ') }}. Predicted: {{ pred | join(' ') }}. A class missing from both lists gets IoU 1. What is the mean IoU over all four classes?",
    "vi": "Bốn lớp A, B, C, D. Nhãn thật: {{ truth | join(' ') }}. Dự đoán: {{ pred | join(' ') }}. Lớp vắng mặt ở cả hai dãy có IoU bằng 1. IoU trung bình của cả bốn lớp là bao nhiêu?",
}
ANSWER = "mean"
SLIPS = [
    ("zero", {"en": "{{ absent }} has no true or predicted pixels, so it contributes 1.",
              "vi": "{{ absent }} không có điểm ảnh thật hay dự đoán, nên đóng góp 1."}),
    ("omit", {"en": "The absent class {{ absent }} still counts in the four-class mean.",
              "vi": "Lớp vắng mặt {{ absent }} vẫn được tính vào trung bình của bốn lớp."}),
    ("accuracy", {"en": "That is the fraction of correct pixels. Mean IoU weights each class equally.",
                  "vi": "Đó là tỉ lệ điểm ảnh được đoán đúng. IoU trung bình cho mỗi lớp trọng số bằng nhau."}),
]
WHY = {
    "en": "{{ seen }} has {{ matches }} matches out of four pixels in its union. No pixel of {{ missed }} is correct. {{ perfect }} matches perfectly and {{ absent }} is absent, so both add 1.",
    "vi": "{{ seen }} khớp ở {{ matches }} trong bốn điểm ảnh thuộc hợp. Lớp {{ missed }} không có điểm nào được đoán đúng. {{ perfect }} khớp hoàn toàn, {{ absent }} vắng mặt, nên cả hai đều góp 1.",
}


HINTS = [
    {"en": "Intersection and union for each class.", "vi": "Phần giao và phần hợp của từng lớp."},
]

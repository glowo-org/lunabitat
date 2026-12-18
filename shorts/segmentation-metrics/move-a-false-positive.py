"""Which classes gain or lose IoU after an error changes labels."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"
COUNT = 6


def make(rng):
    truth, old, new = [str(c) for c in rng.permutation(list("ABC"))]
    union_change = {c: int(c == new) - int(c == old) for c in "ABC"}
    up = next(c for c, change in union_change.items() if change < 0)
    down = next(c for c, change in union_change.items() if change > 0)
    return {"truth": truth, "old": old, "new": new, "up": up, "down": down,
            "swapped": [new, old], "true_class": [truth, new]}


def check(p):
    from fractions import Fraction

    gt = "ABC" + p["truth"]
    before = "ABC" + p["old"]
    after = "ABC" + p["new"]

    def iou(pred, c):
        pairs = list(zip(gt, pred))
        return Fraction(pairs.count((c, c)), sum(c in pair for pair in pairs))

    up = [c for c in "ABC" if iou(after, c) > iou(before, c)]
    down = [c for c in "ABC" if iou(after, c) < iou(before, c)]
    assert up == [p["up"]] and down == [p["down"]]
    assert [*up, *down] not in (p["swapped"], p["true_class"])


ASK = {
    "en": "Each of A, B and C has at least one correct prediction. For one pixel of true class {{ truth }}, the prediction changes from {{ old }} to {{ new }}. Which IoU rises, and which falls?",
    "vi": "Mỗi lớp A, B, C đều có ít nhất một điểm ảnh được đoán đúng. Với một điểm ảnh có nhãn thật là {{ truth }}, dự đoán đổi từ {{ old }} sang {{ new }}. IoU lớp nào tăng, lớp nào giảm?",
}
RIGHT = {"en": "{{ up }} rises, {{ down }} falls", "vi": "{{ up }} tăng, {{ down }} giảm"}
WRONG = [
    ({"en": "{{ swapped[0] }} rises, {{ swapped[1] }} falls", "vi": "{{ swapped[0] }} tăng, {{ swapped[1] }} giảm"},
     {"en": "The new prediction adds an error to {{ new }}, which makes its union larger.",
      "vi": "Dự đoán mới làm lớp {{ new }} có thêm một điểm ảnh bị đoán nhầm, nên phần hợp của lớp này lớn hơn."}),
    ({"en": "{{ true_class[0] }} rises, {{ true_class[1] }} falls", "vi": "{{ true_class[0] }} tăng, {{ true_class[1] }} giảm"},
     {"en": "The pixel was missed for {{ truth }} both times, so its IoU stays the same.",
      "vi": "Cả hai lần đều bỏ sót cùng một điểm ảnh của lớp {{ truth }}, nên IoU lớp này giữ nguyên."}),
]
WHY = {
    "en": "The error leaves the union for {{ old }} and enters the union for {{ new }}. Both intersections stay the same.",
    "vi": "Điểm ảnh bị đoán nhầm rời phần hợp của lớp {{ old }} và đi vào phần hợp của lớp {{ new }}. Phần giao của cả hai lớp giữ nguyên.",
}
HINTS = [
    {"en": "The prediction is wrong before and after, so no intersection changes. For which classes does the union change?", "vi": "Dự đoán sai cả trước lẫn sau, nên không phần giao nào thay đổi. Phần hợp của những lớp nào thay đổi?"},
    {"en": "A pixel wrongly predicted as a class makes the union of that class larger. Which class gets rid of this pixel, and which one gets it?", "vi": "Một điểm ảnh bị đoán nhầm thành lớp nào thì phần hợp của lớp đó to thêm. Lớp nào bớt được điểm ảnh này, và lớp nào phải nhận nó?"},
]

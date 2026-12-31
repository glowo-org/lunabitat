"""Combine two pixel thresholds and a glare exception."""
KIND = "multi"
SECONDS = 26
SEED = "vector-branches/both-masks"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

from itertools import product


def make(rng):
    either = bool(rng.integers(2))
    good, bad = [], []
    for a, b, g in product((False, True), repeat=3):
        keeps = (a or b) and not g if either else a and (b or not g)
        (good if keeps else bad).append((a, b, g))

    cases = [good[i] for i in rng.choice(len(good), 2, replace=False)]
    cases.extend(bad[i] for i in rng.choice(len(bad), 2, replace=False))
    rng.shuffle(cases)
    a, b, g = map(list, zip(*cases))
    kept = [i for i, case in enumerate(cases) if case in good]
    return {"a": a, "b": b, "g": g, "either": either,
            "kept": kept, "rejected": [i for i in range(4) if i not in kept]}


def check(p):
    import numpy as np

    a, b, g = [np.array(p[key], dtype=bool) for key in ("a", "b", "g")]
    selected = (a | b) & ~g if p["either"] else a & (b | ~g)
    assert np.flatnonzero(selected).tolist() == p["kept"]
    assert np.flatnonzero(~selected).tolist() == p["rejected"]


ASK = {
    "en": "For four pixels, `a` marks high redness, `b` high brightness, and `g` glare. Counting from 0, which indices does `{{ '(a | b) & ~g' if either else 'a & (b | ~g)' }}` keep? Tick all.\n\n`a = {{ a }}`\n\n`b = {{ b }}`\n\n`g = {{ g }}`",
    "vi": "Với bốn điểm ảnh, `a` đánh dấu độ đỏ cao, `b` độ sáng cao, `g` vùng loá. Biểu thức `{{ '(a | b) & ~g' if either else 'a & (b | ~g)' }}` giữ các chỉ số nào? Đếm từ 0 và chọn tất cả.\n\n`a = {{ a }}`\n\n`b = {{ b }}`\n\n`g = {{ g }}`",
}
RIGHT = ["{{ kept[0] }}", "{{ kept[1] }}"]
WRONG = [
    ("{{ rejected[%d] }}" % i,
     {"en": "{% if either %}Check the glare flag and whether either score is high at that index.{% else %}Check redness, then evaluate the conditions inside the parentheses.{% endif %}",
      "vi": "{% if either %}Xem điểm ảnh đó có bị loá không và có đạt ít nhất một ngưỡng không.{% else %}Kiểm tra độ đỏ, rồi tính phần trong ngoặc.{% endif %}"})
    for i in range(2)
]
WHY = {
    "en": "{% if either %}The mask keeps a pixel with at least one high score and no glare.{% else %}The mask needs high redness. Then it accepts either high brightness or no glare.{% endif %} That holds at indices {{ kept | join(' and ') }}.",
    "vi": "{% if either %}Mask giữ điểm ảnh đạt ít nhất một ngưỡng và không bị loá.{% else %}Mask cần độ đỏ cao, và thêm ít nhất một trong hai điều kiện: độ sáng cao hoặc không bị loá.{% endif %} Điều kiện đúng tại chỉ số {{ kept | join(' và ') }}.",
}
HINTS = [
    {"en": "Work inside the parentheses for each pixel.", "vi": "Xét phần trong ngoặc riêng cho từng điểm ảnh."},
]

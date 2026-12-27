"""Repair suppression by a box that was already removed."""
KIND = "choice"
SECONDS = 26
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

CODE = """keep = []
for j in range(3):
    if all(iou[i, j] <= t for i in range(j)):
        keep.append(j)"""
OPTIONS = ["keep", "range(j - 1)", "range(1, j)"]


def make(rng):
    ab, bc = rng.integers(5, 8, size=2).tolist()
    ac = ab + bc - 10
    t = int(rng.integers(ac, min(ab, bc)))
    # The two outer boxes can cover the middle one with lengths ab and bc.
    over = [[1, ab / 10, ac / 10], [ab / 10, 1, bc / 10], [ac / 10, bc / 10, 1]]
    refs = [0]
    if ab <= t:
        refs.append(1)
    if ac <= t and (bc <= t or 1 not in refs):
        refs.append(2)

    def outcome(expr):
        kept = []
        for j in range(3):
            compare = {"keep": kept, "range(j - 1)": range(j - 1), "range(1, j)": range(1, j)}[expr]
            if max((over[i][j] for i in compare), default=0) <= t / 10:
                kept.append(j)
        return kept

    right, = [expr for expr in OPTIONS if outcome(expr) == refs]
    return {"t": t / 10, "code": CODE, "over": over, "right": right, "want": refs,
            "ab": ab / 10, "bc": bc / 10, "ac": ac / 10}


def check(p):
    import numpy as np

    over = np.array(p["over"])
    left, want = [0, 1, 2], []
    while left:
        best = left.pop(0)
        want.append(best)
        left = [j for j in left if over[best, j] <= p["t"]]
    assert want == p["want"]

    def run(code):
        scope = {"iou": over, "t": p["t"]}
        exec(code, scope)
        return scope["keep"]

    assert run(p["code"]) == [0] != want
    for expr in OPTIONS:
        code = p["code"].replace("in range(j)", f"in {expr}")
        assert (run(code) == want) == (expr == p["right"])


ASK = {
    "en": "Boxes 0, 1, 2, highest score first. In `iou`, 0–1: {{ ab }}, 1–2: {{ bc }}, 0–2: {{ ac }}. At `t={{ t }}` box 2 is wrongly removed. Replace `range(j)` with what?\n\n```python\n{{ code }}\n```",
    "vi": "Các hộp 0, 1, 2 xếp theo điểm giảm dần. Trong `iou`, các cặp 0–1, 1–2, 0–2 lần lượt có IoU {{ ab }}, {{ bc }}, {{ ac }}. Với `t = {{ t }}`, NMS bỏ nhầm hộp 2. Thay `range(j)` bằng gì?\n\n```python\n{{ code }}\n```",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`range(j - 1)`", {"en": "Skipping only the immediately previous index also stops box 0 from removing box 1.",
                        "vi": "Bỏ qua chỉ số ngay trước cũng làm hộp 0 không còn loại được hộp 1."}),
    ("`range(1, j)`", {"en": "Starting at 1 ignores the highest-scoring box, which should remove box 1 here.",
                      "vi": "Bắt đầu từ 1 thì bỏ qua hộp có điểm cao nhất, trong khi hộp đó phải loại hộp 1."}),
]
WHY = {
    "en": "Box 0 removes box 1 because {{ ab }} > {{ t }}. Box 2 overlaps the kept box 0 by only {{ ac }}, so it stays even though box 1 overlaps it by {{ bc }}.",
    "vi": "Hộp 0 loại hộp 1 vì {{ ab }} > {{ t }}. Hộp 2 chỉ chồng lên hộp 0 đã giữ với IoU {{ ac }}, nên vẫn ở lại dù IoU với hộp 1 là {{ bc }}.",
}
HINTS = [
    {"en": "Which boxes may remove other boxes?", "vi": "Những hộp nào được quyền loại hộp khác?"},
]

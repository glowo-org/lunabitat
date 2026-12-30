"""Match a constant resize shift to the missing offset."""
KIND = "choice"
SECONDS = 25
SEED = "pixel-centres/how-far-off"
COMPOSER = "GPT-6.2 Sol"

COUNT = 10


def make(rng):
    s = int(rng.integers(3, 10))
    bugs = ["i * s", "(i + 0.5) * s", "(i + 0.5) * s - 1"]
    j = int(rng.integers(len(bugs)))
    i = 2
    correct = (i + 0.5) * s - 0.5
    observed = [i * s, (i + 0.5) * s, (i + 0.5) * s - 1][j]
    return {"s": s, "j": j, "shift": abs(observed - correct), "left": observed < correct,
            "order": [j] + [k for k in range(len(bugs)) if k != j],
            "bugs": bugs, "delta": [(s - 1) / 2, 0.5, 0.5]}


def check(p):
    s = p["s"]
    centres = [sum(range(s * i, s * (i + 1))) / s for i in range(3)]
    shift = -p["shift"] if p["left"] else p["shift"]
    matching = [all(eval(code, {}, {"i": i, "s": s}) == x + shift
                    for i, x in enumerate(centres)) for code in p["bugs"]]
    assert matching == [k == p["j"] for k in range(len(matching))]


ASK = {
    "en": "A resize shrinks by `s = {{ s }}`. Every sample lands {{ shift | num }} input pixels to the {{ 'left' if left else 'right' }} of its correct half-pixel position. Pixel 0 is centred at 0 in both rows. Which code mapped output index `i`?",
    "vi": "Một phép đổi cỡ thu ảnh đi `s = {{ s }}` lần. Mỗi vị trí lấy mẫu lệch {{ shift | num }} điểm ảnh vào sang {{ 'trái' if left else 'phải' }} so với vị trí đúng theo quy ước tâm lệch nửa điểm ảnh. Điểm ảnh 0 có tâm tại 0 ở cả hai hàng. Đoạn mã nào đã đổi chỉ số ra `i`?",
}
RIGHT = "`{{ bugs[order[0]] }}`"
WRONG = [
    ("`{{ bugs[order[%d]] }}`" % k,
     {"en": f"That would shift {{{{ delta[order[{k}]] | num }}}} input pixels to the {{{{ 'right' if order[{k}] == 1 else 'left' }}}}.",
      "vi": f"Cách đó làm lệch {{{{ delta[order[{k}]] | num }}}} điểm ảnh vào sang {{{{ 'phải' if order[{k}] == 1 else 'trái' }}}}."})
    for k in (1, 2)
]
WHY = {
    "en": "The correct position is `(i + 0.5) * s - 0.5`. Compared with that, `{{ bugs[j] }}` shifts {{ shift | num }} input pixels to the {{ 'left' if left else 'right' }}.",
    "vi": "Vị trí đúng là `(i + 0.5) * s - 0.5`. So với vị trí đó, `{{ bugs[j] }}` làm lệch {{ shift | num }} điểm ảnh vào sang {{ 'trái' if left else 'phải' }}.",
}

HINTS = [
    {"en": "Where should the first centre land?", "vi": "Tâm đầu tiên đáng lẽ rơi vào đâu?"},
]

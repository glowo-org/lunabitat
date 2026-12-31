"""Match a constant resize shift to the missing offset."""
KIND = "number"
SECONDS = 25
SEED = "pixel-centres/how-far-off"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 10


def make(rng):
    s = int(rng.integers(3, 10))
    code, answer = [
        ("i * s", (1 - s) / 2),
        ("(i + 0.5) * s", 0.5),
        ("(i + 0.5) * s - 1", -0.5),
    ][int(rng.integers(3))]
    return {"s": s, "code": code, "answer": answer, "flipped": -answer}


def check(p):
    s = p["s"]
    for i in range(3):
        block = list(range(s * i, s * (i + 1)))
        midpoint = (block[0] + block[-1]) / 2
        actual = eval(p["code"], {}, {"i": i, "s": s})
        assert actual - midpoint == p["answer"]


ASK = {
    "en": "Shrink a row by `s = {{ s }}`. Output index `i` samples at `{{ code }}`. Relative to its correct half-pixel position, what is the signed shift in input pixels? Right is positive. Both first pixel centres are at 0.",
    "vi": "Thu một hàng đi `s = {{ s }}` lần. Chỉ số ra `i` lấy mẫu tại `{{ code }}`. So với vị trí đúng theo quy ước tâm lệch nửa điểm ảnh, độ lệch là bao nhiêu điểm ảnh vào? Chiều dương sang phải, hai tâm đầu đều ở 0.",
}
ANSWER = "answer"
SLIPS = [
    ("flipped", {"en": "The size is right. Take the actual position minus the correct one.",
                 "vi": "Độ lớn đúng. Lấy vị trí thực tế trừ vị trí đúng."}),
]
WHY = {
    "en": "The correct position is `(i + 0.5) * s - 0.5`. Subtracting it from `{{ code }}` gives {{ answer | num }}.",
    "vi": "Vị trí đúng là `(i + 0.5) * s - 0.5`. Lấy `{{ code }}` trừ vị trí đó được {{ answer | num }}.",
}
HINTS = [
    {"en": "Where should the first centre land?", "vi": "Tâm đầu tiên đáng lẽ rơi vào đâu?"},
]

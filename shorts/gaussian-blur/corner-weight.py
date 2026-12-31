"""The corner of a 3 by 3 Gaussian from its side weight."""
KIND = "number"
SECONDS = 25
SEED = "gaussian-kernel/corner-weight"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    tenths = int(rng.choice([2, 3, 4, 5, 6, 7, 8, 9]))
    return {"side": f"0.{tenths}", "answer": tenths * tenths / 100, "line": (2 * tenths - 10) / 10, "plain": tenths / 10}


def check(p):
    import math

    s = float(p["side"])
    two_var = -1 / math.log(s)  # exp(-1 / two_var) is the side weight
    assert abs(math.exp(-2 / two_var) - p["answer"]) < 1e-9


ASK = {
    "en": "An unnormalised $3 \\times 3$ isotropic Gaussian kernel has weight 1 at the centre and {{ side }} in the middle of each side. What is in the corners?",
    "vi": "Một kernel Gauss đẳng hướng $3 \\times 3$ chưa chuẩn hoá có hệ số 1 ở tâm và {{ side }} ở giữa mỗi cạnh. Ở các góc là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("plain", {"en": "A corner is farther from the centre than the middle of a side, so it weighs less.", "vi": "Góc ở xa tâm hơn điểm giữa cạnh, nên nó nhẹ hơn."}),
    ("line", {"en": "The two axial offsets combine by multiplying their weights, rather than subtracting the same amount twice.", "vi": "Hai độ lệch ngang và dọc làm các hệ số nhân với nhau, chứ không trừ hai lần cùng một lượng."}),
]
WHY = {
    "en": "A corner is one step across and one step down. The squared distances add in the exponent, so the weights multiply: ${{ side }} \\cdot {{ side }} = {{ answer | num }}$.",
    "vi": "Góc cách tâm một bước ngang và một bước dọc. Bình phương các khoảng cách cộng lại ở số mũ, nên các hệ số nhân với nhau: ${{ side }} \\cdot {{ side }} = {{ answer | num }}$.",
}

HINTS = [
    {"en": "Squared distances to side and corner.", "vi": "Bình phương khoảng cách từ tâm đến giữa cạnh và đến góc."},
    {"en": "How do the exponents compare?", "vi": "Hai số mũ của hàm Gauss liên hệ thế nào?"},
]

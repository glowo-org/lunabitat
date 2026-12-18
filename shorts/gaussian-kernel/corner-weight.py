"""The corner of a 3 by 3 Gaussian from its side weight."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"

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
    "en": "A $3 \\times 3$ Gaussian, before normalising, has 1 in the centre and {{ side }} in the middle of each side. What is in the corners?",
    "vi": "Một Gauss $3 \\times 3$, trước khi chuẩn hoá, có 1 ở tâm và {{ side }} ở giữa mỗi cạnh. Ở các góc là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("plain", {"en": "A corner is farther from the centre than the middle of a side, so it weighs less.", "vi": "Góc ở xa tâm hơn điểm giữa cạnh, nên nó nhẹ hơn."}),
    ("line", {"en": "A Gaussian does not fall by equal amounts. Each step multiplies.", "vi": "Gauss không giảm những lượng bằng nhau. Mỗi bước là một phép nhân."}),
]
WHY = {
    "en": "The squared distance is 2 instead of 1, and distances add in the exponent. So the weight is ${{ side }} \\cdot {{ side }} = {{ answer | num }}$: one step across times one step down.",
    "vi": "Bình phương khoảng cách là 2 thay vì 1, và các khoảng cách cộng lại ở số mũ. Nên hệ số là ${{ side }} \\cdot {{ side }} = {{ answer | num }}$: một bước ngang nhân một bước dọc.",
}

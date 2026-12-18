"""The corner of a 3 by 3 Gaussian from its side weight."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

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
    "en": "A corner is one step across and one step down. The squared distances add in the exponent, so the weights multiply: ${{ side }} \\cdot {{ side }} = {{ answer | num }}$.",
    "vi": "Góc cách tâm một bước ngang và một bước dọc. Bình phương các khoảng cách cộng lại ở số mũ, nên các hệ số nhân với nhau: ${{ side }} \\cdot {{ side }} = {{ answer | num }}$.",
}
HINTS = [
    {"en": "You get to a corner with one step across and one step down. What does one step do to the weight?", "vi": "Muốn tới góc thì đi một bước ngang và một bước dọc. Mỗi bước làm gì với hệ số?"},
    {"en": "The step across multiplies the 1 by {{ side }}. The step down multiplies by the same factor once more.", "vi": "Bước ngang nhân số 1 với {{ side }}. Bước dọc lại nhân thêm một lần nữa với đúng số đó."},
]

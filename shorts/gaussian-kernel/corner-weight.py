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
    {"en": "The weight is $e^{-d^2 / 2\\sigma^2}$. What is $d^2$ for a side, and for a corner?", "vi": "Hệ số là $e^{-d^2 / 2\\sigma^2}$. $d^2$ của điểm giữa cạnh là bao nhiêu, của góc là bao nhiêu?"},
    {"en": "$d^2$ goes from 1 to 2, and doubling an exponent squares the number.", "vi": "$d^2$ tăng từ 1 lên 2, mà gấp đôi số mũ thì con số được bình phương."},
]

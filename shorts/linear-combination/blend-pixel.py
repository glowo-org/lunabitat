"""One pixel of a weighted blend of two images."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    a, b = [int(v) for v in rng.choice([20, 40, 60, 100, 120, 160, 180, 200, 220], 2, replace=False)]
    quarter = int(rng.choice([1, 3]))  # the weight of A, in quarters
    return {"a": a, "b": b, "wa": f"0.{25 * quarter}", "wb": f"0.{100 - 25 * quarter}",
            "answer": (quarter * a + (4 - quarter) * b) / 4, "swapped": ((4 - quarter) * a + quarter * b) / 4}


def check(p):
    # the blend lies between the two, at the distance from B that A's weight says
    assert abs((p["answer"] - p["b"]) - float(p["wa"]) * (p["a"] - p["b"])) < 1e-9
    assert float(p["wa"]) + float(p["wb"]) == 1


ASK = {
    "en": r"Two photos are blended as ${{ wa }}\,A + {{ wb }}\,B$. At one pixel, $A = {{ a }}$ and $B = {{ b }}$. What is the blended value?",
    "vi": r"Hai ảnh được trộn theo ${{ wa }}\,A + {{ wb }}\,B$. Tại một điểm ảnh, $A = {{ a }}$ và $B = {{ b }}$. Giá trị sau khi trộn là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [("swapped", {"en": "The two weights changed places: $A$ goes with ${{ wa }}$.", "vi": "Hai hệ số bị đổi chỗ: $A$ đi với ${{ wa }}$."})]
WHY = {
    "en": r"${{ wa }} \cdot {{ a }} + {{ wb }} \cdot {{ b }} = {{ answer | num }}$. Both weights are positive and add up to 1, so the result lies between the two values.",
    "vi": r"${{ wa }} \cdot {{ a }} + {{ wb }} \cdot {{ b }} = {{ answer | num }}$. Hai hệ số đều dương và cộng lại bằng 1, nên kết quả nằm giữa hai giá trị.",
}
HINTS = [
    {"en": "Work in quarters: 0.25 is one quarter, 0.75 is three quarters. Which image counts more here?", "vi": "Hãy tính theo phần tư: 0.25 là một phần tư, 0.75 là ba phần tư. Ở đây ảnh nào được tính nhiều hơn?"},
    {"en": "Take {{ 'one quarter' if wa == '0.25' else 'three quarters' }} of {{ a }} and {{ 'three quarters' if wa == '0.25' else 'one quarter' }} of {{ b }}, then add.", "vi": "Lấy {{ 'một phần tư' if wa == '0.25' else 'ba phần tư' }} của {{ a }} và {{ 'ba phần tư' if wa == '0.25' else 'một phần tư' }} của {{ b }}, rồi cộng lại."},
]

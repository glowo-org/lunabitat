"""One point in two conventions: zero at the left edge, or at the centre of the first pixel."""
KIND = "number"
SECONDS = 20
SEED = "pixel-centres/two-origins"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    edge = int(rng.integers(2, 40)) + float(rng.choice([0.5, 0.6, 0.7, 0.8, 1.0]))  # x from the left edge
    to_centre = bool(rng.integers(2))
    given, answer = (edge, edge - 0.5) if to_centre else (edge - 0.5, edge)
    return {"to_centre": to_centre, "given": round(given, 1), "answer": round(answer, 1), "wrong_way": round(2 * given - answer, 1)}


def check(p):
    # line the two rulers up at the centre of pixel 0: 0.5 on one, 0 on the other
    zero_a, zero_b = (0.5, 0) if p["to_centre"] else (0, 0.5)
    assert abs((p["given"] - zero_a) - (p["answer"] - zero_b)) < 1e-9


ASK = {
    "en": "Program A measures $x$ from the left edge of the image, so pixel 0 covers 0 to 1. Program B puts $x = 0$ at the centre of pixel 0. {{ 'A' if to_centre else 'B' }} finds a point at $x = {{ given | num }}$. What is its $x$ in program {{ 'B' if to_centre else 'A' }}?",
    "vi": "Chương trình A đo $x$ từ mép trái của ảnh, nên điểm ảnh 0 phủ từ 0 đến 1. Chương trình B đặt $x = 0$ tại tâm của điểm ảnh 0. {{ 'A' if to_centre else 'B' }} tìm thấy một điểm ở $x = {{ given | num }}$. Trong chương trình {{ 'B' if to_centre else 'A' }}, $x$ của điểm đó là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("given", {"en": "The two zeros are half a pixel apart, so the same point gets two different numbers.", "vi": "Hai gốc 0 cách nhau nửa điểm ảnh, nên cùng một điểm có hai con số khác nhau."}),
    ("wrong_way", {"en": "Half a pixel, but the wrong way. The centre of pixel 0 is 0.5 in A and 0 in B.", "vi": "Đúng là nửa điểm ảnh, nhưng ngược chiều. Tâm của điểm ảnh 0 là 0.5 trong A và là 0 trong B."}),
]
WHY = {
    "en": "The centre of pixel 0 is 0.5 in A and 0 in B. So A's number is always B's number plus 0.5: ${{ given | num }} {{ '-' if to_centre else '+' }} 0.5 = {{ answer | num }}$.",
    "vi": "Tâm của điểm ảnh 0 là 0.5 trong A và là 0 trong B. Nên số của A luôn bằng số của B cộng 0.5: ${{ given | num }} {{ '-' if to_centre else '+' }} 0.5 = {{ answer | num }}$.",
}
HINTS = [
    {"en": "In A, where is the centre of pixel 0?", "vi": "Trong A, tâm của điểm ảnh 0 ở đâu?"},
]

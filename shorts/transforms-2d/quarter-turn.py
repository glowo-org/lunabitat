"""One coordinate of a point after a quarter turn."""
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        x, y = [int(v) for v in rng.choice([-5, -4, -3, -2, 2, 3, 4, 5], 2)]
        left, axis = bool(rng.integers(2)), int(rng.integers(2))
        if abs(x) != abs(y):
            land = [-y, x] if left else [y, -x]
            return {"p0": [x, y], "left": left, "axis": "xy"[axis], "land": land, "answer": land[axis], "opposite": -land[axis], "other": land[1 - axis]}


def check(p):
    import cmath

    q = complex(*p["p0"]) * cmath.exp((1 if p["left"] else -1) * 1j * cmath.pi / 2)
    assert abs((q.real if p["axis"] == "x" else q.imag) - p["answer"]) < 1e-9


ASK = {
    "en": "With $y$ pointing up, turn the point $({{ p0 | join(', ') }})$ by $90^\\circ$ {% if left %}counterclockwise{% else %}clockwise{% endif %} around the origin. What is the ${{ axis }}$ of the point where it lands?",
    "vi": "Với $y$ hướng lên, quay điểm $({{ p0 | join(', ') }})$ một góc $90^\\circ$ {% if left %}ngược{% else %}cùng{% endif %} chiều kim đồng hồ quanh gốc toạ độ. Toạ độ ${{ axis }}$ của điểm rơi là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("opposite", {"en": "That is a quarter turn the other way.", "vi": "Đó là một phần tư vòng theo chiều ngược lại."}),
    ("other", {"en": "That is the other coordinate of the landing point.", "vi": "Đó là toạ độ còn lại của điểm rơi."}),
]
WHY = {
    "en": "{% if left %}$(1, 0)$ goes to $(0, 1)$ and $(0, 1)$ to $(-1, 0)$, so $(x, y)$ goes to $(-y, x)${% else %}$(1, 0)$ goes to $(0, -1)$ and $(0, 1)$ to $(1, 0)$, so $(x, y)$ goes to $(y, -x)${% endif %}: here $({{ land | join(', ') }})$.",
    "vi": "{% if left %}$(1, 0)$ tới $(0, 1)$ và $(0, 1)$ tới $(-1, 0)$, nên $(x, y)$ tới $(-y, x)${% else %}$(1, 0)$ tới $(0, -1)$ và $(0, 1)$ tới $(1, 0)$, nên $(x, y)$ tới $(y, -x)${% endif %}: ở đây là $({{ land | join(', ') }})$.",
}
HINTS = [
    {"en": "Try the turn on easy points first. Where do $(1, 0)$ and $(0, 1)$ land?", "vi": "Hãy thử phép quay với các điểm dễ trước. $(1, 0)$ và $(0, 1)$ rơi vào đâu?"},
    {"en": "In a quarter turn the two coordinates change places, and one of them changes its sign. A quick sketch shows which one.", "vi": "Khi quay một phần tư vòng, hai toạ độ đổi chỗ cho nhau, và một trong hai đổi dấu. Vẽ nhanh ra là thấy số nào."},
]

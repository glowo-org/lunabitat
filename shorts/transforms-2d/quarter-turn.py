"""A point turned by a quarter turn."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        x, y = [int(v) for v in rng.choice([-4, -3, -2, -1, 1, 2, 3, 4], 2)]
        left = bool(rng.integers(2))
        if abs(x) == abs(y):
            continue
        turned, other = ([-y, x], [y, -x]) if left else ([y, -x], [-y, x])
        return {"p0": [x, y], "left": left, "right": turned, "other": other, "swap": [y, x], "half": [-x, -y]}


def check(p):
    import cmath

    q = complex(*p["p0"]) * cmath.exp((1 if p["left"] else -1) * 1j * cmath.pi / 2)
    assert abs(q - complex(*p["right"])) < 1e-9


ASK = {
    "en": "With $y$ pointing up, turn the point $({{ p0 | join(', ') }})$ by $90^\\circ$ {% if left %}counterclockwise{% else %}clockwise{% endif %} around the origin. Where does it land?",
    "vi": "Với $y$ hướng lên, quay điểm $({{ p0 | join(', ') }})$ một góc $90^\\circ$ {% if left %}ngược{% else %}cùng{% endif %} chiều kim đồng hồ quanh gốc toạ độ. Nó rơi vào đâu?",
}
RIGHT = "$({{ right | join(', ') }})$"
WRONG = [
    ("$({{ other | join(', ') }})$", {"en": "That is a quarter turn the other way.", "vi": "Đó là một phần tư vòng theo chiều ngược lại."}),
    ("$({{ swap | join(', ') }})$", {"en": "Swapping the coordinates alone is a mirror, not a turn.", "vi": "Chỉ đổi chỗ hai toạ độ là phép đối xứng, không phải phép quay."}),
    ("$({{ half | join(', ') }})$", {"en": "That is a half turn.", "vi": "Đó là nửa vòng."}),
]
WHY = {
    "en": "{% if left %}$(1, 0)$ goes to $(0, 1)$ and $(0, 1)$ to $(-1, 0)$, so $(x, y)$ goes to $(-y, x)$.{% else %}$(1, 0)$ goes to $(0, -1)$ and $(0, 1)$ to $(1, 0)$, so $(x, y)$ goes to $(y, -x)$.{% endif %}",
    "vi": "{% if left %}$(1, 0)$ tới $(0, 1)$ và $(0, 1)$ tới $(-1, 0)$, nên $(x, y)$ tới $(-y, x)$.{% else %}$(1, 0)$ tới $(0, -1)$ và $(0, 1)$ tới $(1, 0)$, nên $(x, y)$ tới $(y, -x)$.{% endif %}",
}

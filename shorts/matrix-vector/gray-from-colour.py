"""One row of a colour matrix applied to a pixel."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        w = [[0.25, 0.5, 0.25], [0.5, 0.25, 0.25], [0.25, 0.25, 0.5]][int(rng.integers(3))]
        x = [int(v) for v in rng.choice([20, 40, 60, 80, 100, 120, 160, 200], 3, replace=False)]
        y = sum(a * b for a, b in zip(w, x))
        mean, last = sum(x) / 3, sum(a * b for a, b in zip(w[::-1], x))
        if y == int(y) and abs(mean - y) > 1 and last != y:
            return {"w": w, "x": x, "y": int(y), "flipped": last}


def check(p):
    half = p["w"].index(0.5)
    # a quarter of everything, plus one more quarter of the entry that counts double
    assert p["y"] == (sum(p["x"]) + p["x"][half]) / 4


ASK = {
    "en": r"A row of a colour matrix is $({{ w | join(', ') }})$. The pixel is $(R, G, B) = ({{ x | join(', ') }})$. What does this row give?",
    "vi": r"Một hàng của ma trận đổi màu là $({{ w | join(', ') }})$. Pixel là $(R, G, B) = ({{ x | join(', ') }})$. Hàng này cho giá trị nào?",
}
ANSWER = "y"
SLIPS = [("flipped", {"en": "The weights went in from the wrong end: the first one belongs to $R$.", "vi": "Các hệ số bị lấy ngược: hệ số đầu tiên là của $R$."})]
WHY = {
    "en": r"Row times pixel: ${{ w[0] }} \cdot {{ x[0] }} + {{ w[1] }} \cdot {{ x[1] }} + {{ w[2] }} \cdot {{ x[2] }} = {{ y }}$. Each row of a colour matrix makes one output channel.",
    "vi": r"Hàng nhân pixel: ${{ w[0] }} \cdot {{ x[0] }} + {{ w[1] }} \cdot {{ x[1] }} + {{ w[2] }} \cdot {{ x[2] }} = {{ y }}$. Mỗi hàng của ma trận đổi màu tạo ra một kênh đầu ra.",
}

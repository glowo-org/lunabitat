"""One row of a colour matrix applied to a pixel."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        w = [[0.25, 0.5, 0.25], [0.5, 0.25, 0.25], [0.25, 0.25, 0.5]][int(rng.integers(3))]
        x = [int(v) for v in rng.choice([20, 40, 60, 80, 100, 120, 160, 200], 3, replace=False)]
        y = sum(a * b for a, b in zip(w, x))
        mean, last = sum(x) / 3, sum(a * b for a, b in zip(w[1:] + w[:1], x))
        if y == int(y) and abs(mean - y) > 1 and last != y:
            return {"w": w, "x": x, "y": int(y), "shifted": last}


def check(p):
    half = p["w"].index(0.5)
    # a quarter of everything, plus one more quarter of the entry that counts double
    assert p["y"] == (sum(p["x"]) + p["x"][half]) / 4


ASK = {
    "en": r"One row of a colour correction matrix is $({{ w | join(', ') }})$. The pixel is $(R, G, B) = ({{ x | join(', ') }})$. What output value does this row give?",
    "vi": r"Một hàng của ma trận hiệu chỉnh màu là $({{ w | join(', ') }})$. Điểm ảnh có $(R, G, B) = ({{ x | join(', ') }})$. Hàng này cho giá trị đầu ra bao nhiêu?",
}
ANSWER = "y"
SLIPS = [("shifted", {"en": "The weights went to the wrong channels: the first belongs to $R$, the second to $G$, the third to $B$.", "vi": "Các hệ số bị gán nhầm kênh: hệ số đầu là của $R$, thứ hai của $G$, thứ ba của $B$."})]
WHY = {
    "en": r"Row times pixel: ${{ w[0] }} \cdot {{ x[0] }} + {{ w[1] }} \cdot {{ x[1] }} + {{ w[2] }} \cdot {{ x[2] }} = {{ y }}$. Each row of a colour correction matrix makes one output channel.",
    "vi": r"Hàng nhân điểm ảnh: ${{ w[0] }} \cdot {{ x[0] }} + {{ w[1] }} \cdot {{ x[1] }} + {{ w[2] }} \cdot {{ x[2] }} = {{ y }}$. Mỗi hàng của ma trận hiệu chỉnh màu tạo ra một kênh đầu ra.",
}
HINTS = [
    {"en": "Each weight of the row belongs to one channel, in the same order: $R$, $G$, $B$. What do you do with the three products?", "vi": "Mỗi hệ số của hàng đi với một kênh, theo đúng thứ tự $R$, $G$, $B$. Bạn làm gì với ba tích đó?"},
    {"en": "Take a half of {{ x[w.index(0.5)] }} and a quarter of each of the other two, then add.", "vi": "Lấy một nửa của {{ x[w.index(0.5)] }} và một phần tư của mỗi số trong hai số còn lại, rồi cộng lại."},
]

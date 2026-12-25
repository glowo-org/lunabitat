"""Contrast weighted grayscale with the largest channel used by HSV value."""
KIND = "choice"
SECONDS = 25
SEED = "luma/luma-versus-value"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    channel = int(rng.integers(3))
    weight = [3, 6, 1][channel]
    top = int(rng.choice([5, 10]))
    level = int(rng.choice([n for n in range(1, 10) if n != top and 10 * n != weight * top]))
    grey_p, grey_q = level / 10, weight * top / 100
    grey_rgb = [grey_p] * 3
    pure_rgb = [(1 if top == 10 else 0.5) if i == channel else 0 for i in range(3)]
    # Rotate the labels so either pixel can win either comparison.
    if rng.integers(2):
        a, b, a_y, b_y = grey_rgb, pure_rgb, grey_p, grey_q
    else:
        a, b, a_y, b_y = pure_rgb, grey_rgb, grey_q, grey_p
    return {"a": a, "b": b, "ya": a_y, "yb": b_y,
            "va": max(a), "vb": max(b), "y": "A" if a_y > b_y else "B",
            "v": "A" if max(a) > max(b) else "B"}


def check(p):
    import colorsys
    from fractions import Fraction

    def grey(rgb):
        r, g, b = map(lambda c: Fraction(str(c)), rgb)
        return (3 * r + 6 * g + b) / 10

    values = {label: colorsys.rgb_to_hsv(*p[label.lower()])[2] for label in "AB"}
    shades = {label: grey(p[label.lower()]) for label in "AB"}
    assert len(set(shades.values())) == len(set(values.values())) == 2
    assert max(shades, key=shades.get) == p["y"] and max(values, key=values.get) == p["v"]
    assert [float(shades[k]) for k in "AB"] == [p["ya"], p["yb"]]


ASK = {
    "en": "RGB pixels A $({{ a | join(', ') }})$ and B $({{ b | join(', ') }})$ use $Y = 0.3R + 0.6G + 0.1B$ for grayscale. Which has higher $Y$, and which has higher HSV value $V$?",
    "vi": "Điểm ảnh RGB A $({{ a | join(', ') }})$ và B $({{ b | join(', ') }})$ dùng $Y = 0.3R + 0.6G + 0.1B$ để tính mức xám. Điểm nào có $Y$ lớn hơn, điểm nào có $V$ trong HSV lớn hơn?",
}
RIGHT = "Y: {{ y }}, V: {{ v }}"
WRONG = [
    ("Y: {{ 'B' if y == 'A' else 'A' }}, V: {{ v }}",
     {"en": "The weighted sums are A: {{ ya | num }} and B: {{ yb | num }}.",
      "vi": "Tổng có trọng số của A là {{ ya | num }}, của B là {{ yb | num }}."}),
    ("Y: {{ y }}, V: {{ 'B' if v == 'A' else 'A' }}",
     {"en": "For $V$, compare only the largest channel of each pixel.",
      "vi": "Để tìm $V$, chỉ so kênh lớn nhất của hai điểm ảnh."}),
    ("Y: {{ 'B' if y == 'A' else 'A' }}, V: {{ 'B' if v == 'A' else 'A' }}",
     {"en": "Both come out the other way. $Y$ is the weighted sum of the channels, $V$ the largest channel.",
      "vi": "Cả hai phép so đều ra ngược lại. $Y$ là tổng có trọng số của các kênh, $V$ là kênh lớn nhất."}),
]
WHY = {
    "en": "The weighted sums $Y$ are {{ ya | num }} for A and {{ yb | num }} for B. The largest channels $V$ are {{ va | num }} for A and {{ vb | num }} for B.",
    "vi": "Tổng có trọng số $Y$ của A là {{ ya | num }}, của B là {{ yb | num }}. Giá trị kênh lớn nhất $V$ của A là {{ va | num }}, của B là {{ vb | num }}.",
}
HINTS = [
    {"en": "$Y$ mixes all the channels. What does $V$ take?", "vi": "$Y$ trộn cả ba kênh. Còn $V$ lấy gì?"},
    {"en": "A gray pixel's $Y$: any sum needed?", "vi": "$Y$ của điểm xám: có cần phải tính không?"},
]

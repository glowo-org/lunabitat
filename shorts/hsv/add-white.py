"""What mixing in white does to hue, saturation and value."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8


def make(rng):
    while True:
        low = int(rng.integers(0, 3))
        rgb = [int(v) for v in rng.permutation([low, low + int(rng.integers(0, 3)), low + int(rng.integers(3, 6))])]
        if max(rgb) <= 7:
            return {"rgb": [v / 10 for v in rgb], "add": 0.2, "after": [(v + 2) / 10 for v in rgb]}


def check(p):
    import colorsys

    (h0, s0, v0), (h1, s1, v1) = colorsys.rgb_to_hsv(*p["rgb"]), colorsys.rgb_to_hsv(*p["after"])
    assert abs(h0 - h1) < 1e-9 and s1 < s0 - 1e-9 and v1 > v0


ASK = {
    "en": "You add 0.2 to all three channels of $({{ rgb | map('num') | join(', ') }})$. What happens in HSV?",
    "vi": "Bạn cộng 0.2 vào cả ba kênh của $({{ rgb | map('num') | join(', ') }})$. Điều gì xảy ra trong HSV?",
}
RIGHT = {"en": "$H$ stays, $S$ falls, $V$ rises", "vi": "$H$ giữ nguyên, $S$ giảm, $V$ tăng"}
WRONG = [
    ({"en": "$H$ and $S$ stay, $V$ rises", "vi": "$H$ và $S$ giữ nguyên, $V$ tăng"}, {"en": "That is what multiplying does. Adding the same amount makes the colour paler.", "vi": "Đó là khi nhân. Cộng cùng một lượng thì màu nhạt đi."}),
    ({"en": "$H$ changes, $S$ stays, $V$ rises", "vi": "$H$ đổi, $S$ giữ nguyên, $V$ tăng"}, {"en": "The hue uses only differences between channels, and they do not change.", "vi": "Sắc độ chỉ dùng hiệu giữa các kênh, và chúng không đổi."}),
    ({"en": "$H$ stays, $S$ and $V$ rise", "vi": "$H$ giữ nguyên, $S$ và $V$ tăng"}, {"en": "$S = (\\max - \\min) / \\max$: the top stays, the bottom grows.", "vi": "$S = (\\max - \\min) / \\max$: tử giữ nguyên, mẫu lớn lên."}),
]
WHY = {
    "en": "Adding the same to every channel is mixing in white. The differences stay, so the hue does; the maximum grows, so $V$ rises and $S$ falls.",
    "vi": "Cộng cùng một lượng vào mọi kênh là pha thêm trắng. Các hiệu giữ nguyên nên sắc độ cũng vậy; giá trị lớn nhất tăng nên $V$ tăng và $S$ giảm.",
}
HINTS = [
    {"en": "Look at the largest channel, the smallest channel and their difference. Which of these three change when every channel gets 0.2 more?", "vi": "Hãy nhìn kênh lớn nhất, kênh nhỏ nhất và hiệu của chúng. Khi mọi kênh tăng thêm 0.2, cái nào trong ba cái đó thay đổi?"},
    {"en": "$V = \\max$ and $S = (\\max - \\min) / \\max$. The hue uses only differences between channels.", "vi": "$V = \\max$ và $S = (\\max - \\min) / \\max$. Sắc độ chỉ dùng hiệu giữa các kênh."},
]

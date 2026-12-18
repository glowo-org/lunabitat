"""A hue rule for red, which sits at both ends of the range."""
ALSO = ["color-segmentation"]
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 6


def make(rng):
    t = int(rng.choice([10, 12, 15, 18, 20, 25]))
    return {"t": t, "u": 360 - t}


def check(p):
    t, u = p["t"], p["u"]
    reds = lambda rule: [h for h in range(360) if rule(h)]  # noqa: E731
    want = [h for h in range(360) if min(h, 360 - h) < t]
    rules = [lambda h: h < t or h > u, lambda h: h < t, lambda h: h < t and h > u, lambda h: t < h < u]
    assert [reds(r) == want for r in rules] == [True, False, False, False]


ASK = {
    "en": "You want every pixel whose hue $H$ (0 to 360) is less than ${{ t }}^\\circ$ from pure red. Which rule does it?",
    "vi": "Bạn muốn lấy mọi điểm ảnh có sắc độ $H$ (0 đến 360) cách đỏ thuần chưa tới ${{ t }}^\\circ$. Quy tắc nào đúng?",
}
RIGHT = {"en": "$H < {{ t }}$ or $H > {{ u }}$", "vi": "$H < {{ t }}$ hoặc $H > {{ u }}$"}
WRONG = [
    ("$H < {{ t }}$", {"en": "That misses the reds that lean to pink, just below 360.", "vi": "Cách đó bỏ sót các màu đỏ ngả hồng, ngay dưới 360."}),
    ({"en": "$H < {{ t }}$ and $H > {{ u }}$", "vi": "$H < {{ t }}$ và $H > {{ u }}$"}, {"en": "No hue is both. The mask would be empty.", "vi": "Không sắc độ nào thoả cả hai. Mask sẽ rỗng."}),
    ("${{ t }} < H < {{ u }}$", {"en": "That is everything except red.", "vi": "Đó là mọi màu trừ màu đỏ."}),
]
WHY = {
    "en": "Red sits where the circle closes, at 0 and at 360. So its range has two pieces, joined by *or*.",
    "vi": "Màu đỏ nằm ở chỗ đường tròn khép lại, tại 0 và tại 360. Nên khoảng của nó gồm hai mảnh, nối bằng *hoặc*.",
}
HINTS = [
    {"en": "The hue is a circle, and pure red is at 0. Which hues lie just before it?", "vi": "Sắc độ là một đường tròn, và đỏ thuần nằm ở 0. Những sắc độ nào nằm ngay trước nó?"},
    {"en": "Test each rule with two reds, $H = 5$ and $H = 355$. A good rule takes both.", "vi": "Hãy thử từng quy tắc với hai màu đỏ, $H = 5$ và $H = 355$. Quy tắc đúng phải lấy được cả hai."},
]

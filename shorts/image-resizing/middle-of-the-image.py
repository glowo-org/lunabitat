"""Find the output centre that stays at the input midpoint for two resize maps."""
KIND = "choice"
SECONDS = 20
SEED = "pixel-centres/middle-of-the-image"
COMPOSER = "GPT-6.2 Sol"

COUNT = 8
SCALES = [(2, 3), (3, 5), (2, 5), (4, 3), (3, 7), (4, 5), (5, 3), (2, 7), (5, 5), (3, 3)]


def make(rng):
    s, m = SCALES[int(rng.integers(len(SCALES)))]
    n = s * m
    mid = (n - 1) / 2
    maps = [[(i + 0.5) * n / m - 0.5 for i in range(m)], [i * n / m for i in range(m)]]
    hits = [[i for i, x in enumerate(xs) if x == mid] for xs in maps]
    return {"n": n, "m": m, "s": s, "mid": mid, "i": hits[0][0], "plain_hits": hits[1],
            "plain_at": maps[1][hits[0][0]]}


def check(p):
    from fractions import Fraction

    # A half-pixel map sends the middle output back to the halfway mark of the input.
    assert Fraction(2 * p["i"] + 1, 2 * p["m"]) == Fraction(1, 2)
    index = Fraction(p["mid"]) / p["s"]
    assert p["plain_hits"] == [] and index.denominator != 1


ASK = {
    "en": "Shrink a row from {{ n }} to {{ m }} pixels. Pixel 0 is centred at 0 in both rows. A uses half-pixel centres. B reads at `i * {{ s }}` for output index `i`. Which output centre lands exactly at the input midpoint?",
    "vi": "Thu một hàng từ {{ n }} còn {{ m }} điểm ảnh. Ở cả hai hàng, điểm ảnh 0 có tâm tại 0. A dùng quy ước tâm lệch nửa điểm ảnh. B đọc tại `i * {{ s }}` với chỉ số ra `i`. Tâm ra nào rơi đúng giữa hàng điểm ảnh vào?",
}
RIGHT = {"en": "A: centre {{ i }}. B: none.", "vi": "A: tâm số {{ i }}. B: không có."}
WRONG = [
    ({"en": "A and B: centre {{ i }}.", "vi": "A và B: tâm số {{ i }}."},
     {"en": "B takes the middle index straight to {{ plain_at | num }}, short of the midpoint.",
      "vi": "B nhân thẳng chỉ số ở giữa, ra {{ plain_at | num }}, chưa tới giữa hàng vào."}),
    ({"en": "A: none. B: centre {{ i }}.", "vi": "A: không có. B: tâm số {{ i }}."},
     {"en": "A's middle centre is halfway across both rows. B measures its multiples from the first input centre.",
      "vi": "Tâm giữa của A nằm đúng nửa chiều dài của cả hai hàng. B lấy các bội số tính từ tâm đầu tiên của hàng vào."}),
]
WHY = {
    "en": "A's centre {{ i }} lies halfway across the row at {{ mid | num }}. B reads at multiples of {{ s }}, and none equals {{ mid | num }}.",
    "vi": "Tâm số {{ i }} trong A rơi đúng giữa hàng vào, tại {{ mid | num }}. B đọc tại các bội số của {{ s }}, trong đó không có {{ mid | num }}.",
}

HINTS = [
    {"en": "Where is halfway on the input ruler?", "vi": "Điểm giữa hàng vào ở đâu trên thước?"},
]

"""Recognise different RGB mixtures with the same weighted sum."""
KIND = "multi"
SECONDS = 25
SEED = "luma/same-grey-different-rgb"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    n = int(rng.choice([10, 20, 30]))
    first = int(rng.integers(2))
    same_total = [0, 0, n] if first else [n, 0, n]
    candidates = [[2 * n, 0, 0], [0, n, 0], [0, 0, 6 * n], same_total, [0, n, n]]
    base = candidates.pop(first)
    grey = sum(w * v for w, v in zip((3, 6, 1), base)) // 10
    right = [p for p in candidates if sum(w * v for w, v in zip((3, 6, 1), p)) == 10 * grey]
    wrong = [p for p in candidates if p not in right]
    values = [sum(w * v for w, v in zip((3, 6, 1), p)) // 10 for p in wrong]
    return {"base": base, "grey": grey, "right": right, "wrong": wrong, "values": values,
            "terms": [f"{w} · {max(rgb)}" for rgb in right
                      for w, v in zip(("0.3", "0.6", "0.1"), rgb) if v]}


def check(p):
    from fractions import Fraction

    def grey(rgb):
        r, g, b = rgb
        return Fraction(3 * (r + 2 * g) + b, 10)

    assert grey(p["base"]) == p["grey"]
    assert all(grey(rgb) == p["grey"] for rgb in p["right"])
    assert [grey(rgb) for rgb in p["wrong"]] == p["values"]
    assert all(value != p["grey"] for value in p["values"])


ASK = {
    "en": "Use $Y = 0.3R + 0.6G + 0.1B$. Which other RGB pixels have the same grayscale value as $({{ base | join(', ') }})$? Tick all.",
    "vi": "Dùng $Y = 0.3R + 0.6G + 0.1B$. Những điểm ảnh RGB nào có cùng mức xám với $({{ base | join(', ') }})$? Chọn tất cả.",
}
RIGHT = ["$({{ right[0] | join(', ') }})$", "$({{ right[1] | join(', ') }})$"]
WRONG = [
    ("$({{ wrong[0] | join(', ') }})$", {"en": "The same total across channels can give a lower weighted sum, here {{ values[0] }}.",
                                         "vi": "Tổng ba kênh có thể bằng nhau nhưng khi nhân trọng số thì mức xám thấp hơn, ở đây là {{ values[0] }}."}),
    ("$({{ wrong[1] | join(', ') }})$", {"en": "Green alone already gives {{ grey }}. The added blue raises it to {{ values[1] }}.",
                                         "vi": "Riêng kênh xanh lá đã cho {{ grey }}. Thêm xanh dương làm mức xám tăng lên {{ values[1] }}."}),
]
WHY = {
    "en": "The given pixel gives {{ grey }}. The two matching pixels give {{ terms[0] }} = {{ grey }} and {{ terms[1] }} = {{ grey }}.",
    "vi": "Điểm ảnh đã cho có mức xám {{ grey }}. Hai điểm ảnh cùng mức xám cho {{ terms[0] }} = {{ grey }} và {{ terms[1] }} = {{ grey }}.",
}
HINTS = [
    {"en": "What number must each pixel reach?", "vi": "Mỗi điểm ảnh phải đạt đúng con số nào?"},
    {"en": "Same channel total, same gray?", "vi": "Tổng ba kênh bằng nhau thì mức xám có bằng nhau không?"},
]

"""Distinguish equal-width ranges from fixed rounded integer widths."""
KIND = "choice"
SECONDS = 25
SEED = "histogram/uneven-first-bin"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    bins = int(rng.choice([b for b in range(3, 21) if 0 < 2 * (256 % b) <= b]))
    floor = 256 // bins
    first = (256 + bins - 1) // bins
    second = (512 + bins - 1) // bins
    return {"bins": bins, "right": [first, second], "floor": [floor, 2 * floor], "fixed": [first, 2 * first]}


def check(p):
    from fractions import Fraction

    # Find the first integer that reaches each boundary on the unrounded grid.
    starts = [next(v for v in range(256) if Fraction(v, 256) >= Fraction(i, p["bins"])) for i in (1, 2)]
    assert starts == p["right"]
    assert starts not in [p["floor"], p["fixed"]]
    assert p["floor"] != p["fixed"]


ASK = {
    "en": "Split the range $[0, 256)$ into {{ bins }} equal-width bins, numbered from 0. Include the left edge in each bin. For integer inputs, what are the first values in bins 1 and 2, respectively?",
    "vi": "Chia dải $[0, 256)$ thành {{ bins }} khoảng bằng nhau, đánh số từ 0. Mỗi khoảng lấy cả đầu trái. Hai giá trị nguyên đầu tiên của khoảng 1 và khoảng 2 lần lượt là bao nhiêu?",
}
RIGHT = "{{ right | join(', ') }}"
WRONG = [
    ("{{ floor | join(', ') }}", {"en": "This rounds the bin width down before placing boundaries, so it starts bin 1 too early.",
                                 "vi": "Cách này làm tròn xuống độ rộng trước khi đặt ranh giới, nên khoảng 1 bắt đầu quá sớm."}),
    ("{{ fixed | join(', ') }}", {"en": "Bin 1 starts there, but doubling its rounded start puts bin 2 too far along.",
                                 "vi": "Khoảng 1 bắt đầu đúng chỗ đó, nhưng lấy đôi mốc đã làm tròn thì khoảng 2 bắt đầu quá muộn."}),
]
WHY = {
    "en": "The real boundaries are $256/{{ bins }}$ and $512/{{ bins }}$. Take the first integer at or above each boundary separately: {{ right | join(' and ') }}.",
    "vi": "Hai ranh giới thật là $256/{{ bins }}$ và $512/{{ bins }}$. Ở mỗi ranh giới, lấy số nguyên nhỏ nhất không thấp hơn nó: {{ right | join(' và ') }}.",
}


HINTS = [
    {"en": "Exact bin edges, integer gray values.", "vi": "Ranh giới thật của các khoảng, mức xám nguyên."},
]

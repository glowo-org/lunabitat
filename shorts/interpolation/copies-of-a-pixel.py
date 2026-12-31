"""Count copies across the two axes when only one scale is an integer."""
KIND = "number"
SECONDS = 30
SEED = "nearest-interpolation/copies-of-a-pixel"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    width, out = [(3, 4), (3, 8), (5, 6), (5, 8), (5, 12), (7, 10)][int(rng.integers(6))]
    col = int(rng.integers(1, width - 1))
    centres = [(2 * j + 1) * width // (2 * out) for j in range(out)]
    across = centres.count(col)
    return {"width": width, "out": out, "col": col, "across": across, "answer": 2 * across}


def check(p):
    from fractions import Fraction

    def source(index, n, m):
        centre = Fraction(2 * index + 1, 2 * m)
        distances = [abs(centre - Fraction(2 * j + 1, 2 * n)) for j in range(n)]
        assert distances.count(min(distances)) == 1
        return distances.index(min(distances))

    visited = [(source(y, 3, 6), source(x, p["width"], p["out"]))
               for y in range(6) for x in range(p["out"])]
    assert visited.count((1, p["col"])) == p["answer"]


ASK = {
    "en": "Resize a 3-row, {{ width }}-column image to 6 rows and {{ out }} columns by nearest neighbour with half-pixel centres. How many output pixels copy input pixel `[1, {{ col }}]`? Count indices from 0.",
    "vi": "Phóng ảnh từ 3 hàng, {{ width }} cột lên 6 hàng, {{ out }} cột theo điểm gần nhất (nearest), dùng quy ước tâm lệch nửa điểm ảnh. Có bao nhiêu điểm ảnh ở ảnh ra lấy giá trị từ điểm ảnh nguồn `[1, {{ col }}]`? Chỉ số bắt đầu từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("across", {"en": "This counts the copies in one output row. Two output rows copy input row 1.", "vi": "Đây là số bản sao trong một hàng ra. Có hai hàng ra chép hàng vào số 1."}),
]
WHY = {
    "en": "Exactly {{ across }} output column centres fall inside input column {{ col }}. Two output row centres fall inside input row 1, so there are {{ answer }} copies.",
    "vi": "Có đúng {{ across }} tâm cột của ảnh ra rơi vào cột {{ col }} của ảnh vào. Hai tâm hàng của ảnh ra rơi vào hàng 1, nên có {{ answer }} bản sao.",
}


HINTS = [
    {"en": "Output pixel centres on the input grid.", "vi": "Tâm điểm ảnh ra trên lưới ảnh vào."},
    {"en": "The row and column counts, separately.", "vi": "Đếm riêng theo hàng và theo cột."},
]

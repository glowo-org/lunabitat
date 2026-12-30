"""Choose the result when growing a single column and shrinking its rows."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SIZES = [(4, 2), (6, 3), (8, 2), (8, 3), (8, 4), (6, 2)]


def make(rng):
    height, rows = SIZES[int(rng.integers(len(SIZES)))]
    width = int(rng.integers(2, 4))
    values = [int(v) for v in rng.permutation(range(1, height + 1))]
    centres = [(2 * i + 1) * height // (2 * rows) for i in range(rows)]
    edges = [i * height // rows for i in range(rows)]

    def grid(indices):
        return [[values[i]] * width for i in indices]

    endpoints = [(2 * i * (height - 1) + rows - 1) // (2 * (rows - 1)) for i in range(rows)]
    return {"input": [[v] for v in values], "rows": rows, "width": width,
            "centres": centres, "answer": grid(centres), "edges": grid(edges),
            "endpoints": grid(endpoints)}


def check(p):
    from bisect import bisect_right
    from fractions import Fraction

    h = len(p["input"])
    borders = [Fraction(i, h) for i in range(1, h)]
    row_map = [bisect_right(borders, Fraction(2 * i + 1, 2 * p["rows"])) for i in range(p["rows"])]
    target = [p["input"][i] * p["width"] for i in row_map]
    assert [p[k] == target for k in ("answer", "edges", "endpoints")] == [True, False, False]


ASK = {
    "en": "One column, top to bottom: `{{ input | map('first') | join(', ') }}`. Resize to {{ rows }} rows and {{ width }} columns by nearest neighbour. Use half-pixel centres, taking the lower row at a tie. Which image results?",
    "vi": "Một cột có các giá trị từ trên xuống là `{{ input | map('first') | join(', ') }}`. Đổi thành {{ rows }} hàng, {{ width }} cột bằng láng giềng gần nhất. Dùng tâm lệch nửa điểm ảnh, gặp ranh giới thì lấy hàng dưới. Ảnh nào đúng?",
}
RIGHT = "$ {{ answer | tex }} $"
WRONG = [
    ("$ {{ edges | tex }} $",
     {"en": "Those are the rows hit by the top edges of the output pixels. Sample at their centres.",
      "vi": "Mép trên của các điểm ảnh ra rơi vào các hàng đó. Hãy lấy mẫu tại tâm."}),
    ("$ {{ endpoints | tex }} $",
     {"en": "That aligns the first and last centres of the two columns. For this resize, align their outer edges.",
      "vi": "Cách đó đặt tâm đầu và tâm cuối của hai cột trùng nhau. Ở đây cần căn theo hai mép ngoài của cột."}),
]
WHY = {
    "en": "From top to bottom, the centres land in input rows {{ centres | join(', ') }}, counting from 0. Each output column copies those same values from the only input column.",
    "vi": "Từ trên xuống, các tâm lần lượt rơi vào hàng {{ centres | join(', ') }} của ảnh gốc, tính từ 0. Mỗi cột đầu ra chép cùng các giá trị đó từ cột đầu vào duy nhất.",
}
HINTS = [
    {"en": "Centres of the output rows along the input column.",
     "vi": "Vị trí các tâm hàng đầu ra trên cột đầu vào."},
]

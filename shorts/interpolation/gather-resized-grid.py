"""Choose the NumPy read that gathers both resized axes."""
KIND = "choice"
SECONDS = 25
ALSO = ["fancy-indexing"]
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    h = int(rng.integers(3, 6))
    w = int(rng.choice([4, 6, 8, 10]))
    rows = [(2 * i + 1) * h // 4 for i in range(2)]
    cols = [(2 * j + 1) * w // 4 for j in range(2)]
    edges = [j * w // 2 for j in range(2)]
    return {"h": h, "w": w, "rows": rows, "cols": cols, "edges": edges}


def check(p):
    from fractions import Fraction

    import numpy as np

    image = np.arange(p["h"] * p["w"]).reshape(p["h"], p["w"])
    centres = [Fraction(1, 4), Fraction(3, 4)]
    want = [[image[int(y * p["h"]), int(x * p["w"])] for x in centres] for y in centres]
    rows, cols, edges = p["rows"], p["cols"], p["edges"]
    candidates = [image[rows][:, cols], image[rows, cols], image[rows][:, edges], image[rows, edges]]
    assert [candidate.tolist() == want for candidate in candidates] == [True, False, False, False]


ASK = {
    "en": "Resize 2D NumPy image `a` from {{ h }} rows and {{ w }} columns to $2 \\times 2$. Read input rows `{{ rows }}`. Use half-pixel centres and take the right column at ties. Which nearest-neighbour read is correct?",
    "vi": "Thu ảnh NumPy hai chiều `a` từ {{ h }} hàng, {{ w }} cột xuống $2 \\times 2$. Lấy các hàng đầu vào `{{ rows }}`. Dùng tâm lệch nửa điểm ảnh, lấy cột bên phải nếu tâm nằm trên ranh giới. Lệnh lấy mẫu nào đúng?",
}
RIGHT = "`a[{{ rows }}][:, {{ cols }}]`"
WRONG = [
    ("`a[{{ rows }}, {{ cols }}]`", {"en": "Two index lists in the same brackets pair up, so this returns two pixels instead of a 2 by 2 grid.", "vi": "Hai danh sách trong cùng cặp ngoặc vuông ghép chỉ số theo cặp, nên chỉ lấy hai điểm ảnh thay vì một lưới 2 nhân 2."}),
    ("`a[{{ rows }}][:, {{ edges }}]`", {"en": "Those columns come from the left edges of the output pixels rather than their centres.", "vi": "Các cột đó được chọn theo mép trái của điểm ảnh ra thay vì theo tâm."}),
    ("`a[{{ rows }}, {{ edges }}]`", {"en": "That pairs up row and column indices and uses columns from the left edges, so both the shape and the samples are wrong.", "vi": "Cách này ghép chỉ số hàng với cột theo từng cặp và lấy cột theo mép trái, nên sai cả kích thước lẫn điểm ảnh được lấy."}),
]
WHY = {
    "en": "The two output centres pick columns {{ cols | join(' and ') }}. Read both columns from each selected row to make the full grid.",
    "vi": "Hai tâm đầu ra chọn cột {{ cols | join(' và ') }}. Lấy cả hai cột đó ở mỗi hàng đã chọn để có đủ lưới điểm ảnh.",
}

HINTS = [
    {"en": "The two output centres along a row.", "vi": "Hai tâm điểm ảnh đầu ra trên một hàng."},
    {"en": "A grid of pixels or just pairs of indices?", "vi": "Một lưới điểm ảnh hay chỉ từng cặp chỉ số?"},
]

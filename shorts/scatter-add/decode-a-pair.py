"""Recover the confusion-matrix cell from a flat bin index."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["confusion-matrix"]


def make(rng):
    n = int(rng.integers(3, 7))
    col = int(rng.integers(n - 1))
    row = int(rng.choice([i for i in range(n) if i != col]))
    index = row * n + col
    return {"n": n, "index": index, "row": index // n, "col": index % n, "next": col + 1}


def check(p):
    import numpy as np

    table = np.arange(p["n"] ** 2).reshape(p["n"], p["n"])
    where = np.argwhere(table == p["index"]).tolist()
    assert where == [[p["row"], p["col"]]]
    assert len({(p["row"], p["col"]), (p["col"], p["row"]), (p["row"], p["next"])}) == 3


ASK = {
    "en": "A confusion matrix for {{ n }} classes stores (true, predicted) as `true * {{ n }} + predicted`. Classes start at 0. What pair is bin {{ index }}?",
    "vi": "Ma trận nhầm lẫn có {{ n }} lớp, đánh số từ 0. Mỗi cặp (lớp thật, lớp dự đoán) được mã hoá thành `lớp thật × {{ n }} + lớp dự đoán`. Khoảng (bin) {{ index }} ứng với cặp nào?",
}
RIGHT = "({{ row }}, {{ col }})"
WRONG = [
    ("({{ col }}, {{ row }})", {"en":"The quotient is the true class, and the remainder is the predicted class.","vi":"Thương là lớp thật, còn số dư là lớp dự đoán."}),
    ("({{ row }}, {{ next }})", {"en":"The column is the remainder itself because the class numbers start at zero.","vi":"Cột là chính số dư vì các lớp được đánh số từ 0."}),
]
WHY = {
    "en": "Each full row occupies {{ n }} bins. The full rows before this bin give the true class, and the remainder gives the predicted class.",
    "vi": "Mỗi hàng chiếm {{ n }} khoảng. Số hàng trọn vẹn trước khoảng này cho lớp thật, còn số dư cho lớp dự đoán.",
}
HINTS = [
    {"en": "Go backwards: how many whole times does {{ n }} fit into {{ index }}, and what is left over?", "vi": "Đi ngược lại: trong {{ index }} có bao nhiêu lần trọn vẹn {{ n }}, và còn dư bao nhiêu?"},
    {"en": "Now see which class goes where. In the formula, which class is multiplied by {{ n }}, and which one is only added?", "vi": "Giờ xem số nào ứng với lớp nào. Trong công thức, lớp nào được nhân với {{ n }}, lớp nào chỉ được cộng thêm?"},
]

"""Choose the stride and length for counting pairs with empty rows and columns."""
KIND = "choice"
SECONDS = 25
SEED = "scatter-add/decode-a-pair"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    rows, cols = rng.choice([3, 4, 5, 6], 2, replace=False).tolist()
    code = [
        f"np.bincount(r*{cols} + c, minlength={rows}*{cols})",
        f"np.bincount(r*{rows} + c, minlength={rows}*{cols})",
        f"np.bincount(r*{cols} + c, minlength={cols})",
    ]
    return {"rows": rows, "cols": cols, "code": code}


def check(p):
    import numpy as np

    rows, cols = p["rows"], p["cols"]
    r, c = np.array([0, 1, 1, 0]), np.array([1, 0, 0, 1])
    table = np.zeros((rows, cols), dtype=int)
    np.add.at(table, (r, c), 1)
    good = [expr for expr in p["code"] if np.array_equal(eval(expr, {"np": np, "r": r, "c": c}), table.ravel())]
    assert good == [p["code"][0]]


ASK = {
    "en": "Hough votes have row indices `r` and column indices `c`, both starting at 0. The vote table has {{ rows }} rows and {{ cols }} columns, some empty. Which counts can be reshaped to this table in row order?",
    "vi": "Mỗi phiếu Hough có chỉ số hàng trong `r` và chỉ số cột trong `c`, đều đếm từ 0. Bảng có {{ rows }} hàng và {{ cols }} cột, có cả hàng hoặc cột trống. Kết quả nào có thể đổi kích thước thành bảng này theo thứ tự từng hàng?",
}
RIGHT = "`{{ code[0] }}`"
WRONG = [
    ("`{{ code[1] }}`", {"en": "The gap between row starts must be the number of columns.", "vi": "Khoảng cách giữa đầu hai hàng liên tiếp phải bằng số cột."}),
    ("`{{ code[2] }}`", {"en": "This minimum length only reserves one row. Empty rows at the end can vanish.", "vi": "Độ dài tối thiểu này chỉ chừa chỗ cho một hàng. Các hàng trống ở cuối có thể biến mất."}),
]
WHY = {
    "en": "Reserve {{ cols }} consecutive counters per row, then use `c` as the offset within the row. The minimum length reserves every row.",
    "vi": "Chừa {{ cols }} bộ đếm liên tiếp cho mỗi hàng, rồi dùng `c` làm vị trí trong hàng. Độ dài tối thiểu giữ đủ tất cả các hàng.",
}


HINTS = [
    {"en": "The gap between two row starts.", "vi": "Khoảng cách giữa đầu hai hàng liên tiếp."},
    {"en": "What if the last cells get no votes?", "vi": "Nếu những ô cuối không có phiếu thì sao?"},
]

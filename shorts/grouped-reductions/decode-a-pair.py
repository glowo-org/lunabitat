"""Choose the stride and length for counting pairs with empty rows and columns."""
KIND = "choice"
SECONDS = 25
SEED = "scatter-add/decode-a-pair"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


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
    def always_works(expr):
        for row, col in np.ndindex(rows, cols):
            table = np.zeros((rows, cols), dtype=int)
            table[row, col] = 1
            scope = {"np": np, "r": np.array([row]), "c": np.array([col])}
            if not np.array_equal(eval(expr, scope), table.ravel()):
                return False
        return True

    good = [expr for expr in p["code"] if always_works(expr)]
    assert good == [p["code"][0]]


ASK = {
    "en": "Each vote has its row index in `r` and column index in `c`, starting at 0. The table has {{ rows }} rows and {{ cols }} columns. Which counts always reshape in row order to the correct table, even when the last cells are empty?",
    "vi": "Mỗi phiếu bầu có chỉ số hàng trong `r` và chỉ số cột trong `c`, đều bắt đầu từ 0. Bảng phiếu có {{ rows }} hàng và {{ cols }} cột. Kết quả đếm nào luôn reshape theo từng hàng thành đúng bảng, kể cả khi các ô cuối trống?",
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

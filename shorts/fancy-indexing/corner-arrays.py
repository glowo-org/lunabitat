"""Gather exactly one table value per rectangle corner."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8
CORNERS = [
    ("top-left", "trên bên trái", 0, 1),
    ("top-right", "trên bên phải", 0, 3),
    ("bottom-left", "dưới bên trái", 2, 1),
    ("bottom-right", "dưới bên phải", 2, 3),
]


def make(rng):
    en, vi, y, x = CORNERS[int(rng.integers(len(CORNERS)))]
    cols = [y, x]
    if rng.integers(2):
        cols.reverse()
    row, col = ("p", "q") if cols[0] == y else ("q", "p")
    return {"en": en, "vi": vi, "cols": cols, "y": y, "x": x, "row": row, "col": col}


def check(p):
    import numpy as np

    rects = np.array([[0, 2, 3, 5], [1, 3, 4, 6], [2, 4, 5, 7]])
    S = np.arange(64).reshape(8, 8)
    arrays = dict(zip("pq", [rects[:, i] for i in p["cols"]]))
    y, x = arrays[p["row"]], arrays[p["col"]]
    want = [S[rect[p["y"]], rect[p["x"]]] for rect in rects]
    assert np.array_equal(S[y, x], want)
    assert not np.array_equal(S[x, y], want)
    assert not np.array_equal(S[y][:, x], want)


ASK = {
    "en": "Each row of `rects` is `[y0, x0, y1, x1]`. Read the 2D lookup table `S` at each rectangle’s {{ en }} bound pair. Take `p = rects[:, {{ cols[0] }}]` and `q = rects[:, {{ cols[1] }}]`. Which returns a 1D array, one value per rectangle?",
    "vi": "Mỗi hàng của `rects` có dạng `[y0, x0, y1, x1]`. Bảng tra 2D `S` cần được đọc tại cặp cận ở góc {{ vi }} của từng hình. Đặt `p = rects[:, {{ cols[0] }}]` và `q = rects[:, {{ cols[1] }}]`. Biểu thức nào trả về mảng 1D, một giá trị tại góc đó cho mỗi hình?",
}
RIGHT = "`S[{{ row }}, {{ col }}]`"
WRONG = [
    ("`S[{{ col }}, {{ row }}]`", {"en": "The bounds do pair up, but the row and column are swapped.",
                                    "vi": "Hai cận đã được ghép theo cặp, nhưng hàng và cột bị đảo chỗ."}),
    ("`S[{{ row }}][:, {{ col }}]`", {"en": "That takes every chosen column from every chosen row, including pairs from different rectangles.",
                                     "vi": "Cách đó lấy mọi cột đã chọn trên mọi hàng đã chọn, kể cả các cặp thuộc hai hình khác nhau."}),
]
WHY = {
    "en": "`{{ row }}` holds row bounds and `{{ col }}` holds column bounds. One pair of index arrays matches their entries position by position.",
    "vi": "`{{ row }}` chứa cận hàng, còn `{{ col }}` chứa cận cột. Đặt cả hai mảng chỉ số trong cùng cặp ngoặc vuông để ghép từng phần tử tương ứng.",
}

HINTS = [
    {"en": "Follow one rectangle through p and q.", "vi": "Theo dõi một hình chữ nhật qua p và q."},
    {"en": "Could the row and column come from different rectangles?", "vi": "Hàng và cột có thể lấy từ hai hình khác nhau không?"},
]

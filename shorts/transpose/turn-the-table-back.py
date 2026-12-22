"""Undoing a rotation on a whole table of points."""
KIND = "choice"
SECONDS = 25
ALSO = ["transforms-2d"]
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 10

ROWS = ["P @ R.T", "Q @ R", "Q @ R.T", "R.T @ Q", "-Q @ R"]
COLUMNS = ["R @ P", "R.T @ Q", "R @ Q", "Q @ R", "-R.T @ Q"]


def make(rng):
    rows, n, deg = bool(rng.integers(2)), int(rng.choice([50, 100, 200, 500])), int(rng.choice([20, 30, 40, 50, 70]))
    return {"rows": rows, "n": n, "deg": deg, "done": (ROWS if rows else COLUMNS)[0], "lines": (ROWS if rows else COLUMNS)[1:]}


def check(p):
    import numpy as np

    t = np.deg2rad(p["deg"])
    R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    P = np.random.default_rng(5).normal(size=(p["n"], 2))
    P = P if p["rows"] else P.T
    Q = eval(p["done"], {"P": P, "R": R})
    first = (Q[0] if p["rows"] else Q[:, 0]), (P[0] if p["rows"] else P[:, 0])
    assert np.allclose(R @ first[1], first[0])  # Q does hold the turned points

    def back(line):
        try:
            return np.allclose(eval(line, {"Q": Q, "R": R}), P)
        except ValueError:
            return False

    assert [bool(back(line)) for line in p["lines"]] == [True, False, False, False]


ASK = {
    "en": "The table `P` holds {{ n }} points $(x, y)$, one per {% if rows %}row{% else %}column{% endif %}. `Q = {{ done }}` turned them all by ${{ deg }}^\\circ$, with the rotation matrix `R`. Which line gives `P` back?",
    "vi": "Bảng `P` chứa {{ n }} điểm $(x, y)$, mỗi {% if rows %}hàng{% else %}cột{% endif %} một điểm. `Q = {{ done }}` đã quay tất cả một góc ${{ deg }}^\\circ$, với ma trận quay `R`. Dòng nào cho lại `P`?",
}
RIGHT = "`{{ lines[0] }}`"
WRONG = [
    ("`{{ lines[1] }}`", {"en": "This is the same step once more: the points are now turned by ${{ 2 * deg }}^\\circ$.", "vi": "Đây là làm lại đúng bước đó: giờ các điểm bị quay ${{ 2 * deg }}^\\circ$."}),
    ("`{{ lines[2] }}`", {"en": "The points are the {% if rows %}rows{% else %}columns{% endif %} of `Q`, so the matrix has to stand on the {% if rows %}right{% else %}left{% endif %}. On this side the shapes do not fit.", "vi": "Các điểm là {% if rows %}hàng{% else %}cột{% endif %} của `Q`, nên ma trận phải đứng bên {% if rows %}phải{% else %}trái{% endif %}. Ở bên này, kích thước không khớp."}),
    ("`{{ lines[3] }}`", {"en": "The minus sign adds a half turn: every point ends across the origin from where it belongs.", "vi": "Dấu trừ thêm vào nửa vòng quay: mọi điểm rơi vào chỗ đối xứng với chỗ đúng qua gốc toạ độ."}),
]
WHY = {
    "en": "The transpose of a rotation turns back, so each point needs $R^\\top$. {% if rows %}Points in rows take the matrix on their right, transposed, and $(R^\\top)^\\top = R$.{% else %}Points in columns take the matrix on their left, just as it is.{% endif %}",
    "vi": "Chuyển vị của một phép quay thì quay ngược lại, nên mỗi điểm cần $R^\\top$. {% if rows %}Điểm xếp theo hàng thì nhân ma trận vào bên phải, ở dạng chuyển vị, và $(R^\\top)^\\top = R$.{% else %}Điểm xếp theo cột thì nhân ma trận vào bên trái, giữ nguyên như vậy.{% endif %}",
}
HINTS = [
    {"en": "Turning back means turning by $-{{ deg }}^\\circ$. How do you get that matrix from `R`?",
     "vi": "Quay ngược lại nghĩa là quay một góc $-{{ deg }}^\\circ$. Từ `R` lấy ma trận đó bằng cách nào?"},
    {"en": "`Q = {{ done }}` applies `R` to every point. Write that kind of line for `Q`, with the back-turning matrix in the place of `R`.",
     "vi": "`Q = {{ done }}` áp dụng `R` cho mọi điểm. Hãy viết một dòng cùng dạng cho `Q`, đặt ma trận quay ngược vào chỗ của `R`."},
]

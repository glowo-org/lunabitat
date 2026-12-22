"""One entry of a product of two matrices."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        A, B = [[[int(v) for v in r] for r in rng.integers(-3, 6, (2, 2))] for _ in range(2)]
        i, j = [int(v) for v in rng.integers(0, 2, 2)]
        dot = lambda x, y: sum(a * b for a, b in zip(x, y))  # noqa: E731
        column = lambda M, k: [M[0][k], M[1][k]]  # noqa: E731
        row, col = A[i], column(B, j)
        y, other_order, cell = dot(row, col), dot(B[i], column(A, j)), A[i][j] * B[i][j]
        rows = dot(row, B[j])
        if 0 not in [v for r in A + B for v in r] and len({y, other_order, cell, rows}) == 4:
            return {"A": A, "B": B, "i": i + 1, "j": j + 1, "row": row, "col": col, "y": y, "other_order": other_order, "cell": cell, "rows": rows}


def check(p):
    import numpy as np

    # where A sends the j-th column of B
    A, B = np.array(p["A"]), np.array(p["B"])
    b = B[:, p["j"] - 1]
    assert (b[0] * A[:, 0] + b[1] * A[:, 1])[p["i"] - 1] == p["y"]


ASK = {
    "en": "$A = {{ A | tex }}$, $B = {{ B | tex }}$. What is the entry of $AB$ in row {{ i }}, column {{ j }}?",
    "vi": "$A = {{ A | tex }}$, $B = {{ B | tex }}$. Phần tử của $AB$ ở hàng {{ i }}, cột {{ j }} bằng bao nhiêu?",
}
ANSWER = "y"
SLIPS = [
    ("other_order", {"en": "That is the entry of $BA$. In $AB$, the row comes from $A$ and the column from $B$.", "vi": "Đó là phần tử của $BA$. Trong $AB$, hàng lấy từ $A$ và cột lấy từ $B$."}),
    ("cell", {"en": "You multiplied the two entries at that place. The product takes a whole row and a whole column.", "vi": "Bạn đã nhân hai phần tử ở đúng vị trí đó. Tích này cần cả một hàng và cả một cột."}),
    ("rows", {"en": "You used row {{ j }} of $B$. A row of $A$ meets a column of $B$.", "vi": "Bạn đã dùng hàng {{ j }} của $B$. Một hàng của $A$ gặp một cột của $B$."}),
]
WHY = {
    "en": "Row {{ i }} of $A$ meets column {{ j }} of $B$: $({{ row[0] }})({{ col[0] }}) + ({{ row[1] }})({{ col[1] }}) = {{ y }}$.",
    "vi": "Hàng {{ i }} của $A$ gặp cột {{ j }} của $B$: $({{ row[0] }})({{ col[0] }}) + ({{ row[1] }})({{ col[1] }}) = {{ y }}$.",
}
HINTS = [
    {"en": "Which row of which matrix, and which column of the other, make this one entry?",
     "vi": "Hàng nào của ma trận nào, và cột nào của ma trận kia, tạo ra phần tử này?"},
    {"en": "Take row {{ i }} of $A$ and column {{ j }} of $B$. Multiply them pair by pair, then add.",
     "vi": "Lấy hàng {{ i }} của $A$ và cột {{ j }} của $B$. Nhân từng cặp phần tử, rồi cộng lại."},
]

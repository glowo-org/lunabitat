"""Find the entries and totals after swapping rows and columns."""
KIND = "multi"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    a, b, c, d = rng.permutation([1, 2, 3, 4]).tolist()
    i = int(rng.integers(2))
    j = 1 - i
    table = [[a, b], [c, d]]
    row = sum(table[i])
    column = table[0][i] + table[1][i]
    return {"table": table, "i": i, "j": j, "entry": table[j][i],
            "old_entry": table[i][j], "row": row, "column": column}


def check(p):
    import numpy as np

    before = np.array(p["table"])
    after = before.T
    i, j = p["i"], p["j"]
    assert after[i, j] == p["entry"] != p["old_entry"]
    assert after[i].sum() == p["column"] != p["row"]


ASK = {
    "en": "Swap rows and columns in $M = {{ table | tex }}$. Indices start at 0. Which statements about the new matrix are true? Tick all.",
    "vi": "Đổi hàng thành cột trong $M = {{ table | tex }}$. Chỉ số bắt đầu từ 0. Những câu nào đúng về ma trận mới? Chọn tất cả.",
}
RIGHT = [
    "$M[{{ i }},{{ j }}] = {{ entry }}$",
    {"en": "Row {{ i }} sums to {{ column }}.", "vi": "Tổng hàng {{ i }} bằng {{ column }}."},
]
WRONG = [
    ("$M[{{ i }},{{ j }}] = {{ old_entry }}$",
     {"en": "That is the old entry. The new entry comes from the opposite side of the diagonal.",
      "vi": "Đó là ô cũ. Ô mới lấy giá trị từ phía đối diện qua đường chéo."}),
    ({"en": "Row {{ i }} sums to {{ row }}.", "vi": "Tổng hàng {{ i }} bằng {{ row }}."},
     {"en": "That is the old row total. The new row is the old column.",
      "vi": "Đó là tổng của hàng cũ. Hàng mới lấy từ cột cũ."}),
]
WHY = {
    "en": "$M[{{ i }},{{ j }}]$ takes the old $M[{{ j }},{{ i }}]$, which is {{ entry }}. Row {{ i }} takes column {{ i }} and its total, {{ column }}.",
    "vi": "$M[{{ i }},{{ j }}]$ lấy giá trị {{ entry }} từ ô $M[{{ j }},{{ i }}]$ cũ. Hàng {{ i }} lấy từ cột {{ i }} nên có tổng là {{ column }}.",
}
HINTS = [
    {"en": "The new row {{ i }}: where did it come from?", "vi": "Hàng {{ i }} mới từ đâu mà ra?"},
    {"en": "Which two entries trade places?", "vi": "Hai phần tử nào đổi chỗ cho nhau?"},
]

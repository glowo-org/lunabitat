"""Read a confusion matrix whose rows are the predicted classes."""
KIND = "multi"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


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
    "en": "The confusion matrix $M = {{ table | tex }}$ has true classes on rows and predicted classes on columns. Another tool gives the same counts as $T$, with predicted classes on rows. Indices start at 0. Which statements are true? Tick all.",
    "vi": "Ma trận nhầm lẫn $M = {{ table | tex }}$ có hàng là lớp thật, cột là lớp dự đoán. Một công cụ khác cho cùng các số đếm này trong $T$, nhưng hàng là lớp dự đoán. Chỉ số bắt đầu từ 0. Những câu nào đúng? Chọn tất cả.",
}
RIGHT = [
    "$T[{{ i }},{{ j }}] = {{ entry }}$",
    {"en": "Row {{ i }} of $T$ sums to {{ column }}.", "vi": "Tổng hàng {{ i }} của $T$ bằng {{ column }}."},
]
WRONG = [
    ("$T[{{ i }},{{ j }}] = {{ old_entry }}$",
     {"en": "That is $M[{{ i }},{{ j }}]$. In $T$ the predicted class comes first.",
      "vi": "Đó là $M[{{ i }},{{ j }}]$. Trong $T$, lớp dự đoán đứng trước."}),
    ({"en": "Row {{ i }} of $T$ sums to {{ row }}.", "vi": "Tổng hàng {{ i }} của $T$ bằng {{ row }}."},
     {"en": "That is the total of row {{ i }} of $M$. Row {{ i }} of $T$ is column {{ i }} of $M$.",
      "vi": "Đó là tổng hàng {{ i }} của $M$. Hàng {{ i }} của $T$ là cột {{ i }} của $M$."}),
]
WHY = {
    "en": "$T$ is $M$ with rows and columns swapped. So $T[{{ i }},{{ j }}] = M[{{ j }},{{ i }}] = {{ entry }}$, and row {{ i }} of $T$ is column {{ i }} of $M$, with total {{ column }}.",
    "vi": "$T$ là $M$ đổi hàng thành cột. Vậy $T[{{ i }},{{ j }}] = M[{{ j }},{{ i }}] = {{ entry }}$, và hàng {{ i }} của $T$ là cột {{ i }} của $M$, có tổng {{ column }}.",
}
HINTS = [
    {"en": "Row {{ i }} of $T$: where is it in $M$?", "vi": "Hàng {{ i }} của $T$ nằm ở đâu trong $M$?"},
    {"en": "Which two entries trade places?", "vi": "Hai phần tử nào đổi chỗ cho nhau?"},
]

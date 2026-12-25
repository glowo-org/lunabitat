"""confusion-matrix, in short: what See why opens, with one matrix and what its row, column and diagonal say."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Confusion matrix", "vi": "Ma trận nhầm lẫn"}
ALSO = ["error matrix", "contingency table"]

TEXT = {
    "en": r"""A **confusion matrix** counts pairs: $M[i, j]$ is how many pixels (or images) of true class $i$ were predicted as class $j$.

![](figure:read)

The **diagonal** holds the correct predictions: its sum divided by the total is the accuracy. All other entries are mistakes.

Every class gets a row and a column, even one that never occurs: both are then zeros.

`np.add.at(M, (truth, pred), 1)` counts every pair, repeated ones too ([scatter-add](concept:grouped-reductions)).

**The trap.** Some tools put predictions on the rows: that is the transpose of $M$.""",
    "vi": r"""**Ma trận nhầm lẫn** (confusion matrix) đếm các cặp: $M[i, j]$ là số điểm ảnh (hoặc số ảnh) thuộc lớp thật $i$ được đoán là lớp $j$.

![](figure:read)

**Đường chéo** chứa các dự đoán đúng. Lấy tổng đường chéo chia cho tổng cả ma trận thì được độ chính xác. Mọi phần tử khác là đoán nhầm.

Lớp nào cũng có một hàng và một cột, kể cả lớp không xuất hiện lần nào: khi đó cả hai toàn số 0.

`np.add.at(M, (truth, pred), 1)` đếm đủ mọi cặp, kể cả cặp lặp lại ([scatter-add](concept:grouped-reductions)).

**Chỗ dễ sai.** Có công cụ đặt dự đoán ở hàng. Đó là chuyển vị của $M$.""",
}

COUNTS = [[7, 1, 0], [2, 5, 1], [0, 3, 6]]
#: The class whose row and column are marked.
PICK = 1
WORDS = {
    "en": {"pred": "predicted class", "true": "true class", "row": ("{n} pixels", "truly are class {c}"), "col": "{n} pixels were predicted as class {c}"},
    "vi": {"pred": "lớp dự đoán", "true": "lớp thật", "row": ("{n} điểm ảnh", "thật sự là lớp {c}"), "col": "{n} điểm ảnh được đoán là lớp {c}"},
}


def figures(p, lang):
    """One matrix: a row and a column with their sums, and the diagonal."""
    w, n, cell = WORDS[lang], len(COUNTS), 40
    left, top = 92, 50
    right, under = left + n * cell, top + n * cell
    f = canvas(right + 118, under + 40)
    f.matrix(COUNTS, at=(left, top), cell=cell, rows={PICK: "blue"}, cols={PICK: "orange"},
             fills={(i, i): "green" for i in range(n)}, strong=[(i, i) for i in range(n)], shade=0.2)
    f.note(((left + right) / 2, 12), w["pred"], "ink")
    f.note((left - 34, top + n * cell / 2), w["true"], "ink", anchor="end")
    for k in range(n):
        f.note((left + (k + 0.5) * cell, top - 15), str(k), "orange" if k == PICK else "gray")
        f.note((left - 17, top + (k + 0.5) * cell), str(k), "blue" if k == PICK else "gray")
    for k, line in enumerate(w["row"]):
        f.note((right + 14, top + (PICK + 0.5) * cell - 8 + 16 * k), line.format(n=sum(COUNTS[PICK]), c=PICK), "blue", anchor="start")
    f.note((left + (PICK + 0.5) * cell, under + 20), w["col"].format(n=sum(r[PICK] for r in COUNTS), c=PICK), "orange")
    return {"read": f}

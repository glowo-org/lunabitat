"""Find the number of predictions of one class, right or wrong."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    a, b, c, d = rng.permutation([1, 2, 3, 4]).tolist()
    label = int(rng.integers(2))
    table = [[a, b], [c, d]]
    column = [row[label] for row in table]
    return {"table": table, "label": label, "column": column,
            "answer": sum(column), "row": sum(table[label]), "diagonal": table[label][label]}


def check(p):
    from collections import Counter

    predictions = Counter()
    for row in p["table"]:
        for label, count in enumerate(row):
            predictions.update([label] * count)
    assert predictions[p["label"]] == p["answer"]
    assert p["answer"] not in (p["row"], p["diagonal"])


ASK = {
    "en": "In the confusion matrix $M = {{ table | tex }}$, rows are true labels and columns are predicted labels, starting at 0. How many pixels were predicted as class {{ label }}?",
    "vi": "Trong ma trận nhầm lẫn $M = {{ table | tex }}$, hàng là nhãn thật, cột là nhãn dự đoán, đánh số từ 0. Có bao nhiêu điểm ảnh được dự đoán là lớp {{ label }}?",
}
ANSWER = "answer"
SLIPS = [
    ("row", {"en": "The row counts pixels whose true label is {{ label }}.",
             "vi": "Hàng đếm các điểm ảnh có nhãn thật là {{ label }}."}),
    ("diagonal", {"en": "The diagonal counts only the correct predictions of {{ label }}.",
                  "vi": "Ô trên đường chéo chỉ đếm những điểm ảnh lớp {{ label }} được đoán đúng."}),
]
WHY = {
    "en": "Column {{ label }} holds all predictions of {{ label }}. Its total is ${{ column[0] }} + {{ column[1] }} = {{ answer }}$.",
    "vi": "Cột {{ label }} chứa mọi dự đoán là lớp {{ label }}. Tổng cột là ${{ column[0] }} + {{ column[1] }} = {{ answer }}$.",
}
HINTS = [
    {"en": "Which true labels can end up predicted as {{ label }}?", "vi": "Những nhãn thật nào có thể được đoán thành {{ label }}?"},
]

"""Decide what to inspect when no pixel was predicted as a class."""
KIND = "choice"
SECONDS = 17
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    label = int(rng.integers(2))
    n = int(rng.integers(6, 13))
    rows = [[], []]
    for missed in (0, 2):
        table = [[0, 0], [0, 0]]
        table[1 - label][1 - label] = n - missed
        table[label][1 - label] = missed
        rows[bool(missed)] = table

    def totals(t):
        return {"row": sum(t[label]), "column": sum(row[label] for row in t),
                "diagonal": t[label][label]}

    before, after = map(totals, rows)
    right, = [name for name in before if before[name] != after[name]]
    return {"label": label, "n": n, "right": right, "tables": rows}


def check(p):
    from collections import Counter

    label = p["label"]
    for table in p["tables"]:
        pixels = [(i, j) for i, row in enumerate(table)
                  for j, count in enumerate(row) for _ in range(count)]
        truth, pred = map(Counter, zip(*pixels))
        missed = sum(i == label and j != label for i, j in pixels)
        assert len(pixels) == p["n"]
        # When 0 pixels are predicted as this class, the row alone counts all misses.
        assert p["right"] == "row" and truth[label] == missed
        # The predicted count and the diagonal entry both stay 0, even with 2 misses.
        assert pred[label] == 0 and pixels.count((label, label)) == 0
    assert p["tables"][0][label][1 - label] == 0
    assert p["tables"][1][label][1 - label] == 2


ASK = {
    "en": "Of {{ n }} pixels, none was predicted as class {{ label }}. Were any true class {{ label }} pixels missed? The confusion matrix has truth on rows and predictions on columns. What do you check first?",
    "vi": "Trong {{ n }} điểm ảnh, không điểm nào được đoán là lớp {{ label }}. Có bỏ sót điểm ảnh nào thật sự thuộc lớp {{ label }} không? Ma trận nhầm lẫn có hàng là lớp thật, cột là dự đoán. Trước tiên xem gì?",
}
RIGHT = {"en": "{% if right == 'row' %}The sum of row {{ label }}.{% endif %}",
         "vi": "{% if right == 'row' %}Tổng hàng {{ label }}.{% endif %}"}
WRONG = [
    ({"en": "The sum of column {{ label }}.", "vi": "Tổng cột {{ label }}."},
     {"en": "That counts predictions of the class, and you already know there are zero.",
      "vi": "Đó là số dự đoán vào lớp này, mà bạn đã biết số đó bằng 0."}),
    ({"en": "The diagonal entry for class {{ label }}.", "vi": "Ô trên đường chéo của lớp {{ label }}."},
     {"en": "That counts correct predictions of this class and misses every pixel you are looking for.",
      "vi": "Ô đó đếm những điểm ảnh của lớp này được đoán đúng, nên bỏ qua đúng những điểm bạn cần tìm."}),
]
WHY = {
    "en": "Column {{ label }} already sums to 0. Among the {{ n }} pixels, every one counted in row {{ label }} is a miss.",
    "vi": "Tổng cột {{ label }} đã biết là 0. Trong {{ n }} điểm ảnh, cứ điểm nào được đếm ở hàng {{ label }} thì điểm đó bị bỏ sót.",
}
HINTS = [
    {"en": "Where is a missed class {{ label }} pixel counted?", "vi": "Điểm ảnh lớp {{ label }} bị bỏ sót thì được đếm ở đâu?"},
]

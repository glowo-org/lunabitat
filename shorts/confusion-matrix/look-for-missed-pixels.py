"""Decide what to inspect when no pixel was predicted as a class, or none truly has it."""
KIND = "choice"
SECONDS = 17
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    label = int(rng.integers(2))
    n = int(rng.integers(6, 13))
    missed_one = bool(rng.integers(2))
    rows = [[], []]
    for wrong in (0, 2):
        table = [[0, 0], [0, 0]]
        table[1 - label][1 - label] = n - wrong
        i, j = (label, 1 - label) if missed_one else (1 - label, label)
        table[i][j] = wrong
        rows[bool(wrong)] = table

    def totals(t):
        return {"row": sum(t[label]), "column": sum(row[label] for row in t),
                "diagonal": t[label][label]}

    before, after = map(totals, rows)
    right, = [name for name in before if before[name] != after[name]]
    return {"label": label, "n": n, "missed": missed_one, "right": right,
            "other": "column" if right == "row" else "row", "tables": rows}


def check(p):
    from collections import Counter

    label = p["label"]
    for table in p["tables"]:
        pixels = [(i, j) for i, row in enumerate(table)
                  for j, count in enumerate(row) for _ in range(count)]
        truth, pred = map(Counter, zip(*pixels))
        missed = sum(i == label and j != label for i, j in pixels)
        false = sum(i != label and j == label for i, j in pixels)
        assert len(pixels) == p["n"]
        sums = {"row": truth[label], "column": pred[label]}
        # The sum of the key counts the mistakes in question, one by one.
        assert sums[p["right"]] == (missed if p["missed"] else false)
        # The other sum and the diagonal entry both stay 0, with 2 mistakes as with none.
        assert sums[p["other"]] == 0 and pixels.count((label, label)) == 0
    assert [sum(i != j for i in range(2) for j in range(2) for _ in range(t[i][j])) for t in p["tables"]] == [0, 2]


ASK = {
    "en": "{% if missed %}Of {{ n }} pixels, none was predicted as class {{ label }}. Were any true class {{ label }} pixels missed?{% else %}Of {{ n }} pixels, none truly belongs to class {{ label }}. Was any pixel wrongly predicted as class {{ label }}?{% endif %} The confusion matrix has truth on rows and predictions on columns. What do you check first?",
    "vi": "{% if missed %}Trong {{ n }} điểm ảnh, không điểm nào được đoán là lớp {{ label }}. Có bỏ sót điểm ảnh nào thật sự thuộc lớp {{ label }} không?{% else %}Trong {{ n }} điểm ảnh, không điểm nào thật sự thuộc lớp {{ label }}. Có điểm ảnh nào bị đoán nhầm là lớp {{ label }} không?{% endif %} Ma trận nhầm lẫn có hàng là lớp thật, cột là dự đoán. Trước tiên xem gì?",
}
RIGHT = {"en": "The sum of {{ right }} {{ label }}.",
         "vi": "Tổng {% if right == 'row' %}hàng{% else %}cột{% endif %} {{ label }}."}
WRONG = [
    ({"en": "The sum of {{ other }} {{ label }}.", "vi": "Tổng {% if other == 'row' %}hàng{% else %}cột{% endif %} {{ label }}."},
     {"en": "{% if missed %}That counts predictions of the class, and you already know there are zero.{% else %}That counts the pixels truly of this class, and you already know there are zero.{% endif %}",
      "vi": "{% if missed %}Đó là số dự đoán vào lớp này, mà bạn đã biết số đó bằng 0.{% else %}Đó là số điểm ảnh thật sự thuộc lớp này, mà bạn đã biết số đó bằng 0.{% endif %}"}),
    ({"en": "The diagonal entry for class {{ label }}.", "vi": "Ô trên đường chéo của lớp {{ label }}."},
     {"en": "That counts correct predictions of this class and misses every pixel you are looking for.",
      "vi": "Ô đó đếm những điểm ảnh của lớp này được đoán đúng, nên bỏ qua đúng những điểm bạn cần tìm."}),
]
WHY = {
    "en": "{% if missed %}Column {{ label }} already sums to 0. Among the {{ n }} pixels, every one counted in row {{ label }} is a miss.{% else %}Row {{ label }} already sums to 0. Among the {{ n }} pixels, every one counted in column {{ label }} is a wrong prediction.{% endif %}",
    "vi": "{% if missed %}Tổng cột {{ label }} đã biết là 0. Trong {{ n }} điểm ảnh, cứ điểm nào được đếm ở hàng {{ label }} thì điểm đó bị bỏ sót.{% else %}Tổng hàng {{ label }} đã biết là 0. Trong {{ n }} điểm ảnh, cứ điểm nào được đếm ở cột {{ label }} thì điểm đó bị đoán nhầm.{% endif %}",
}
HINTS = [
    {"en": "{% if missed %}Where is a missed class {{ label }} pixel counted?{% else %}Where is a pixel wrongly predicted as class {{ label }} counted?{% endif %}",
     "vi": "{% if missed %}Điểm ảnh lớp {{ label }} bị bỏ sót thì được đếm ở đâu?{% else %}Điểm ảnh bị đoán nhầm là lớp {{ label }} thì được đếm ở đâu?{% endif %}"},
]

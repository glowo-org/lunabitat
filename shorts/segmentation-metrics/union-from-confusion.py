"""The class union read from a confusion matrix."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
ALSO = ["confusion-matrix"]


def make(rng):
    a, b, c, d = [int(n) for n in rng.integers(1, 6, size=4)]
    label = int(rng.integers(2))
    diagonal = [a, d][label]
    return {"matrix": [[a, b], [c, d]], "label": label, "union": diagonal + b + c,
            "twice": 2 * diagonal + b + c, "intersection": diagonal}


def check(p):
    gt, pred = [], []
    for i, row in enumerate(p["matrix"]):
        for j, count in enumerate(row):
            gt.extend([i] * count)
            pred.extend([j] * count)
    included = sum(p["label"] in pair for pair in zip(gt, pred))
    assert included == p["union"] and included not in (p["twice"], p["intersection"])


ASK = {
    "en": "The confusion matrix is $M = {{ matrix | tex }}$, with true labels on rows and predictions on columns. How many pixels are in the union for class {{ label }}?",
    "vi": "Ma trận nhầm lẫn là $M = {{ matrix | tex }}$, với nhãn thật theo hàng và nhãn dự đoán theo cột. Phần hợp của lớp {{ label }} có bao nhiêu điểm ảnh?",
}
ANSWER = "union"
SLIPS = [
    ("twice", {"en": "The class diagonal was counted twice when adding the row and column.", "vi": "Cộng hàng và cột thì ô đường chéo của lớp bị tính hai lần."}),
    ("intersection", {"en": "The diagonal entry alone counts only the intersection.", "vi": "Riêng ô đường chéo chỉ đếm phần giao."}),
]
WHY = {
    "en": "The row counts true class {{ label }} and the column counts predicted class {{ label }}. Add them and subtract their shared diagonal entry once.",
    "vi": "Hàng đếm nhãn thật là {{ label }}, cột đếm nhãn dự đoán là {{ label }}. Cộng hai tổng rồi trừ đi ô đường chéo chung một lần.",
}

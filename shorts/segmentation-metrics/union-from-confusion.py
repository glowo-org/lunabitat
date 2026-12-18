"""The class union read from a confusion matrix."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"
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
    ("twice", {"en": "The class diagonal was counted twice when adding the row and column.", "vi": "Cộng hàng và cột thì phần tử đường chéo của lớp bị tính hai lần."}),
    ("intersection", {"en": "The diagonal entry alone counts only the intersection.", "vi": "Riêng phần tử đường chéo chỉ đếm phần giao."}),
]
WHY = {
    "en": "Row {{ label }} counts the pixels of true class {{ label }}, and column {{ label }} those predicted as {{ label }}. Add both sums, then subtract the diagonal entry they share once.",
    "vi": "Hàng {{ label }} đếm các điểm ảnh có nhãn thật {{ label }}, cột {{ label }} đếm các điểm ảnh được đoán là {{ label }}. Cộng hai tổng rồi trừ đi phần tử chung trên đường chéo một lần.",
}
HINTS = [
    {"en": "The union holds every pixel whose true label is {{ label }} or whose prediction is {{ label }}. Where in $M$ are they?", "vi": "Phần hợp gồm mọi điểm ảnh có nhãn thật là {{ label }} hoặc được đoán là {{ label }}. Chúng nằm ở đâu trong $M$?"},
    {"en": "Counting from 0, take row {{ label }} and column {{ label }}. Which entry lies in both? Count it only once.", "vi": "Đếm từ 0, lấy hàng {{ label }} và cột {{ label }}. Phần tử nào nằm trong cả hai? Chỉ tính nó một lần."},
]

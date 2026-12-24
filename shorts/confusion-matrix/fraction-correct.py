"""Read the fraction of correct predictions from the diagonal."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    correct = int(rng.choice([2, 6, 8]))
    a = int(rng.integers(1, correct))
    b = int(rng.integers(1, 10 - correct))
    d, c = correct - a, 10 - correct - b
    return {"table": [[a, b], [c, d]], "a": a, "d": d, "correct": correct,
            "answer": correct / 10, "errors": (b + c) / 10}


def check(p):
    pairs = [(i, j) for i, row in enumerate(p["table"]) for j, n in enumerate(row) for _ in range(n)]
    right = sum(truth == prediction for truth, prediction in pairs)
    assert right / len(pairs) == p["answer"]
    assert right == p["correct"] and p["answer"] != p["errors"]


ASK = {
    "en": "This confusion matrix has true labels on rows and predictions on columns: ${{ table | tex }}$. What fraction of all predictions are correct? Give a decimal.",
    "vi": "Ma trận nhầm lẫn ${{ table | tex }}$ có nhãn thật theo hàng và dự đoán theo cột. Dự đoán đúng chiếm bao nhiêu trong tổng số dự đoán? Hãy ghi số thập phân.",
}
ANSWER = "answer"
SLIPS = [
    ("errors", {"en": "You counted the entries off the diagonal, where the predicted and true labels differ.",
                "vi": "Bạn cộng các ô ngoài đường chéo, nơi nhãn dự đoán khác nhãn thật."}),
    ("correct", {"en": "That is the count of correct predictions. Divide it by the total of 10.",
                 "vi": "Đó là số dự đoán đúng. Chia cho tổng số dự đoán là 10."}),
]
WHY = {
    "en": "The diagonal gives ${{ a }} + {{ d }} = {{ correct }}$ correct predictions out of 10, so the fraction is {{ answer | num }}.",
    "vi": "Đường chéo cho ${{ a }} + {{ d }} = {{ correct }}$ dự đoán đúng trên tổng số 10, nên tỉ lệ là {{ answer | num }}.",
}
HINTS = [
    {"en": "Which cells hold the correct predictions?", "vi": "Dự đoán đúng nằm ở những ô nào?"},
]

"""Keep rows and columns for class labels that did not occur."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    n = int(rng.integers(4, 9))
    seen = int(rng.integers(2, n))
    return {"n": n, "seen": seen, "answer": [len(range(n))] * 2,
            "observed": [len(range(seen))] * 2, "extra": [len(range(n + 1))] * 2}


def check(p):
    import numpy as np

    labels = np.arange(p["seen"])
    table = np.bincount(labels * p["n"] + labels, minlength=p["n"] ** 2)
    assert list(table.reshape(p["n"], -1).shape) == p["answer"]
    assert p["answer"] not in (p["observed"], p["extra"])


ASK = {
    "en": "The labels for {{ n }} classes start at 0. Only the first {{ seen }} occur in the true or predicted labels. How many rows and columns should the confusion matrix have?",
    "vi": "Nhãn của {{ n }} lớp được đánh số từ 0. Chỉ {{ seen }} lớp đầu tiên xuất hiện trong nhãn thật hoặc nhãn dự đoán. Ma trận nhầm lẫn cần bao nhiêu hàng và cột?",
}
RIGHT = r"${{ answer[0] }} \times {{ answer[1] }}$"
WRONG = [
    (r"${{ observed[0] }} \times {{ observed[1] }}$",
     {"en": "That drops every class not seen in this set of pixels.",
      "vi": "Cách này bỏ hết các lớp không xuất hiện trong nhóm điểm ảnh này."}),
    (r"${{ extra[0] }} \times {{ extra[1] }}$",
     {"en": "Class 0 is already one of the {{ n }} classes.",
      "vi": "Lớp 0 đã nằm trong số {{ n }} lớp."}),
]
WHY = {
    "en": "All {{ n }} classes get a row and a column. Only the first {{ seen }} of each can have nonzero counts here.",
    "vi": "Mỗi lớp trong số {{ n }} lớp có một hàng và một cột. Ở đây, chỉ {{ seen }} hàng và {{ seen }} cột đầu mới có thể chứa số khác 0.",
}
HINTS = [
    {"en": "What if the next image has another class?", "vi": "Nếu ảnh tiếp theo có lớp khác thì sao?"},
]

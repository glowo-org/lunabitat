"""Update a classification error count after correcting a repeated pair."""
KIND = "number"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    i, j, k = rng.permutation(3).tolist()
    corrected = int(rng.integers(2, 4))
    missed = int(rng.integers(1, 4))
    false_alarms = int(rng.integers(1, 4))
    query_missed = bool(rng.integers(2))
    matrix = [[0] * 3 for _ in range(3)]
    for c in range(3):
        matrix[c][c] = int(rng.integers(4, 7))
    matrix[i][j] = corrected
    matrix[i][k] = missed
    matrix[k][j] = false_alarms
    matrix[j][i] = 1
    answer = missed if query_missed else false_alarms
    return {"matrix": matrix, "i": i, "j": j, "corrected": corrected, "query_missed": query_missed,
            "answer": answer, "before": answer + corrected, "once": answer + corrected - 1}


def check(p):
    from collections import Counter

    i, j = p["i"], p["j"]
    pairs = [(a, b) for a, row in enumerate(p["matrix"])
             for b, n in enumerate(row) for _ in range(n)]
    changes = Counter(pairs)[i, j]
    updated = [(a, i if (a, b) == (i, j) else b) for a, b in pairs]

    def errors(samples):
        return sum(a != b and (a == i if p["query_missed"] else b == j) for a, b in samples)

    once = pairs.copy()
    once[once.index((i, j))] = (i, i)
    assert changes == p["corrected"]
    assert [errors(samples) for samples in (updated, pairs, once)] == [p["answer"], p["before"], p["once"]]


ASK = {
    "en": "Confusion matrix $M={{ matrix | tex }}$ has true classes on rows, numbered from 0. Correct every class {{ i }} pixel predicted as {{ j }}. How many {% if query_missed %}class {{ i }} pixels are still misclassified{% else %}pixels are still wrongly predicted as class {{ j }}{% endif %}?",
    "vi": "Ma trận nhầm lẫn $M={{ matrix | tex }}$ có hàng ứng với lớp thật, đánh số từ 0. Sửa tất cả điểm ảnh lớp {{ i }} bị đoán thành lớp {{ j }}. Có bao nhiêu điểm ảnh {% if query_missed %}lớp {{ i }} vẫn bị đoán sai{% else %}vẫn bị đoán nhầm thành lớp {{ j }}{% endif %}?",
}
ANSWER = "answer"
SLIPS = [
    ("before", {"en": "This is the count before the corrections.", "vi": "Đây là số đếm trước khi sửa."}),
    ("once", {"en": "All {{ corrected }} pixels in the cell are corrected.", "vi": "Cả {{ corrected }} điểm ảnh trong ô này đều đã được sửa."}),
]
WHY = {
    "en": "All {{ corrected }} pixels counted at $M[{{ i }},{{ j }}]$ move to the diagonal. The off-diagonal total in {{ 'row ' ~ i if query_missed else 'column ' ~ j }} falls from {{ before }} to {{ answer }}.",
    "vi": "Cả {{ corrected }} điểm ảnh được đếm ở $M[{{ i }},{{ j }}]$ chuyển sang đường chéo. Tổng ngoài đường chéo của {{ 'hàng ' ~ i if query_missed else 'cột ' ~ j }} giảm từ {{ before }} xuống {{ answer }}.",
}
HINTS = [
    {"en": "Which axis describes the errors asked for?", "vi": "Các lỗi được hỏi nằm theo hàng hay theo cột?"},
]

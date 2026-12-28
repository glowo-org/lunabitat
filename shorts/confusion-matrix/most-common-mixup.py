"""Find the most frequent direction of misclassification."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    source, target, other = rng.permutation(3).tolist()
    count = int(rng.integers(3, 6))
    table = [[0] * 3 for _ in range(3)]
    table[source][target] = count
    table[target][source] = 1
    table[other][target] = count - 1
    table[other][other] = count + 1
    table[source][source] = 1
    return {"table": table, "source": source, "target": target, "other": other,
            "count": count, "runner": count - 1}


def check(p):
    from collections import Counter

    errors = Counter((i, j) for i, row in enumerate(p["table"])
                     for j, n in enumerate(row) if i != j for _ in range(n))
    assert errors.most_common(1) == [((p["source"], p["target"]), p["count"])]
    assert errors[p["target"], p["source"]] == 1
    assert errors[p["other"], p["target"]] == p["runner"]


ASK = {
    "en": "In the confusion matrix $M = {{ table | tex }}$, rows are true classes and columns are predicted classes, starting at 0. Which misclassification occurs most often?",
    "vi": "Trong ma trận nhầm lẫn $M = {{ table | tex }}$, hàng là lớp thật, cột là lớp dự đoán, đánh số từ 0. Kiểu nhầm nào xảy ra nhiều nhất?",
}
RIGHT = {"en": "true {{ source }}, predicted {{ target }}", "vi": "thật là {{ source }}, đoán là {{ target }}"}
WRONG = [
    ({"en": "true {{ target }}, predicted {{ source }}", "vi": "thật là {{ target }}, đoán là {{ source }}"},
     {"en": "That is the reverse error. It occurs once.",
      "vi": "Đó là kiểu nhầm theo chiều ngược lại, chỉ xảy ra một lần."}),
    ({"en": "true {{ other }}, predicted {{ target }}", "vi": "thật là {{ other }}, đoán là {{ target }}"},
     {"en": "That pair occurs {{ runner }} times. The larger count in row {{ other }} is on the diagonal.",
      "vi": "Cặp đó xuất hiện {{ runner }} lần. Số lớn hơn ở hàng {{ other }} nằm trên đường chéo."}),
]
WHY = {
    "en": "The largest entry off the diagonal is $M[{{ source }},{{ target }}] = {{ count }}$. It counts true {{ source }} pixels predicted as {{ target }}.",
    "vi": "Ô lớn nhất ngoài đường chéo là $M[{{ source }},{{ target }}] = {{ count }}$. Ô này đếm số điểm ảnh lớp {{ source }} bị đoán thành lớp {{ target }}.",
}
HINTS = [
    {"en": "Which cells are mistakes at all?", "vi": "Những ô nào mới là đoán nhầm?"},
    {"en": "$M[i,j]$: which index is the true class?", "vi": "$M[i,j]$: chỉ số nào là lớp thật?"},
]

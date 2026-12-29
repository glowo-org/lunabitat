"""Judge equal accuracy when the models catch different numbers of a small class."""
KIND = "choice"
SECONDS = 23
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    small = int(rng.integers(2, 5))
    big = int(rng.integers(small + 2, 10))
    label = int(rng.integers(2))
    tables = [[[big, 0], [small, 0]], [[big - 1, 1], [small - 1, 1]]]
    if label == 0:
        tables = [[row[::-1] for row in t[::-1]] for t in tables]
    if rng.integers(2):
        tables.reverse()
    best = max(range(2), key=lambda i: tables[i][label][label])
    return {"a": tables[0], "b": tables[1], "label": label, "better": "AB"[best],
            "worse": "BA"[best], "right_count": big, "total": big + small}


def check(p):
    from collections import Counter

    lookup = {}
    for name in "AB":
        lookup[name] = Counter(i for i, row in enumerate(p[name.lower()])
                               for j, count in enumerate(row) if i == j for _ in range(count))

    # Class c has 1 correct pixel in the better model and 0 in the other.
    c = p["label"]
    better, worse = lookup[p["better"]], lookup[p["worse"]]
    assert better[c] == 1 > worse[c] == 0
    # The other class loses one correct prediction, so neither total is higher.
    assert worse[1 - c] == better[1 - c] + 1
    assert better.total() == worse.total() == p["right_count"]
    assert sum(map(sum, p["a"])) == sum(map(sum, p["b"])) == p["total"]


ASK = {
    "en": "Two models label the same pixels. In their confusion matrices, rows are true classes and columns are predicted classes. A: ${{ a | tex }}$. B: ${{ b | tex }}$. Somebody concludes: “Same accuracy, so both find class {{ label }} equally well.” What do the counts show?",
    "vi": "Hai mô hình dự đoán trên cùng nhóm điểm ảnh. Trong ma trận nhầm lẫn của chúng, hàng là lớp thật, cột là lớp dự đoán. A: ${{ a | tex }}$. B: ${{ b | tex }}$. Có người kết luận: “Độ chính xác bằng nhau, vậy hai mô hình tìm lớp {{ label }} tốt như nhau.” Các số đếm cho thấy gì?",
}
RIGHT = {"en": "{{ better }} gets more class {{ label }} pixels right.",
         "vi": "{{ better }} đoán đúng nhiều điểm ảnh lớp {{ label }} hơn."}
WRONG = [
    ({"en": "Both get equally many class {{ label }} pixels right.", "vi": "Cả hai đoán đúng số điểm ảnh lớp {{ label }} bằng nhau."},
     {"en": "Equal totals on the diagonal do not make the individual counts equal.",
      "vi": "Tổng đường chéo bằng nhau không có nghĩa là từng ô bằng nhau."}),
    ({"en": "{{ better }} gets more pixels right overall.", "vi": "{{ better }} đoán đúng nhiều điểm ảnh hơn nếu tính chung."},
     {"en": "That counts the extra correct pixel in one class and misses the one lost in the other.",
      "vi": "Bạn tính một điểm đúng tăng thêm ở lớp này mà bỏ qua một điểm đúng mất đi ở lớp kia."}),
]
WHY = {
    "en": "{{ better }} gets 1 pixel of class {{ label }} right, {{ worse }} gets none. Both have {{ right_count }} of {{ total }} pixels right overall.",
    "vi": "{{ better }} đoán đúng 1 điểm ảnh lớp {{ label }}, còn {{ worse }} không đoán đúng điểm nào của lớp đó. Tính chung, cả hai đều đúng {{ right_count }} trên {{ total }} điểm ảnh.",
}
HINTS = [
    {"en": "Which cells does accuracy add together?", "vi": "Độ chính xác cộng những ô nào lại với nhau?"},
]

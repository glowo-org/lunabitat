"""Find a label list on which swapped confusion-matrix axes change the counts."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

CODE = "M = np.zeros((3, 3), int)\nnp.add.at(M, (pred, truth), 1)"


def make(rng):
    a, b, c = rng.permutation(3).tolist()
    cases = [
        [(a, b), (a, b) if rng.integers(2) else (a, a), (c, c)],
        [(a, b), (b, a), (c, c)],
        [(a, a), (b, b), (c, c)],
    ]
    pairs = [[case[int(i)] for i in rng.permutation(3)] for case in cases]
    right, = [case for case in pairs if sorted(case) != sorted((j, i) for i, j in case)]
    i, j = next((i, j) for i, j in right if i != j)
    return {"code": CODE, "right": right, "wrong": [case for case in pairs if case != right],
            "i": i, "j": j, "count": right.count((i, j))}


def check(p):
    import numpy as np

    for option, fails in [(p["right"], True), *((v, False) for v in p["wrong"])]:
        truth, pred = map(np.array, zip(*option))
        scope = {"np": np, "truth": truth, "pred": pred}
        exec(p["code"], scope)
        expected = np.bincount(3 * truth + pred, minlength=9).reshape(3, 3)
        assert (not np.array_equal(scope["M"], expected)) == fails
        if fails:
            i, j = p["i"], p["j"]
            assert expected[i, j] == scope["M"][j, i] == p["count"]
            assert scope["M"][i, j] == 0


ASK = {
    "en": "Rows of `M` should be true classes, columns predicted classes. `np.add.at` adds 1 for every pair. Each option lists three (true, predicted) pairs. Which gives a wrong matrix?\n\n```python\n{{ code }}\n```",
    "vi": "Ma trận `M` phải có hàng là lớp thật, cột là lớp dự đoán. `np.add.at` cộng 1 cho từng cặp. Mỗi phương án liệt kê ba cặp (thật, dự đoán). Phương án nào cho ma trận sai?\n\n```python\n{{ code }}\n```",
}
RIGHT = "`({{ right[0] | join(', ') }}), ({{ right[1] | join(', ') }}), ({{ right[2] | join(', ') }})`"
WRONG = [
    ("`({{ wrong[0][0] | join(', ') }}), ({{ wrong[0][1] | join(', ') }}), ({{ wrong[0][2] | join(', ') }})`",
     {"en": "The two mistakes go in opposite directions and occur once each, so swapping them leaves both counts at 1.",
      "vi": "Hai kiểu nhầm ngược chiều nhau và đều xảy ra một lần, nên đổi chỗ thì cả hai ô vẫn bằng 1."}),
    ("`({{ wrong[1][0] | join(', ') }}), ({{ wrong[1][1] | join(', ') }}), ({{ wrong[1][2] | join(', ') }})`",
     {"en": "All three pairs have matching labels, so swapping their indices leaves them on the same diagonal cells.",
      "vi": "Cả ba cặp đều có hai nhãn giống nhau, nên đổi chỗ hai chỉ số vẫn ra đúng ô trên đường chéo."}),
]
WHY = {
    "en": "True {{ i }} predicted as {{ j }} occurs {% if count == 1 %}once, and true {{ j }} predicted as {{ i }} never{% else %}{{ count }} times{% endif %}. The program puts that count in `M[{{ j }}, {{ i }}]` instead of `M[{{ i }}, {{ j }}]`.",
    "vi": "Lớp thật {{ i }} bị đoán thành {{ j }} xảy ra {{ count }} lần{% if count == 1 %}, còn chiều ngược lại thì không có lần nào{% endif %}. Chương trình ghi số đếm vào `M[{{ j }}, {{ i }}]`, trong khi ô đúng là `M[{{ i }}, {{ j }}]`.",
}
HINTS = [
    {"en": "`pred` or `truth`: which one picks the row?", "vi": "`pred` hay `truth` là chỉ số hàng?"},
    {"en": "When does swapping rows with columns change nothing?", "vi": "Khi nào đổi hàng thành cột mà ma trận vẫn y như cũ?"},
]

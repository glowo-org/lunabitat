"""Repair the denominator of a class IoU computed from a confusion matrix."""
KIND = "choice"
SECONDS = 27
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["segmentation-metrics"]


def make(rng):
    c = int(rng.integers(2))
    hit, extra = [(1, 3), (2, 3), (2, 6), (3, 7)][int(rng.integers(4))]
    miss = int(rng.integers(extra + 1))
    overshot = bool(rng.integers(2))
    other = 2 if hit == 1 else 1
    table = [[0, 0], [0, 0]]
    table[c][c], table[1 - c][1 - c] = hit, other
    table[c][1 - c], table[1 - c][c] = miss, extra - miss
    code = "hit = M[c, c]\nn = M[c].sum() + M[:, c].sum()"
    if overshot:
        code += " - 2 * hit"
    code += "\niou = hit / n"
    n = 2 * hit + extra - (2 * hit if overshot else 0)
    target = hit + extra
    # the other class is added where n is too small and taken away where it is too large, so the sign tells nothing
    outside = "n + M[1-c, 1-c]" if overshot else "n - M[1-c, 1-c]"
    changes = {"n - hit": n - hit, "n + hit": n + hit, outside: n + other if overshot else n - other}
    right, = [expr for expr, count in changes.items() if count == target]
    return {"c": c, "table": table, "code": code, "n": n, "hit": hit, "target": target, "iou": hit / target,
            "right": right, "outside": outside, "opposite": "n - hit" if overshot else "n + hit",
            "overshot": overshot}


def check(p):
    import numpy as np

    table, c = np.array(p["table"]), p["c"]
    pixels = [(i, j) for i, row in enumerate(table)
              for j, count in enumerate(row) for _ in range(count)]
    true = {k for k, (i, _) in enumerate(pixels) if i == c}
    pred = {k for k, (_, j) in enumerate(pixels) if j == c}
    want = len(true & pred) / len(true | pred)

    def run(code):
        scope = {"M": table, "c": c}
        exec(code, scope)
        return scope["iou"]

    assert len(true | pred) == p["target"] and want == p["iou"]
    assert run(p["code"]) != want
    for denom in (p["right"], p["opposite"], p["outside"]):
        code = p["code"].replace("hit / n", f"hit / ({denom})")
        assert (run(code) == want) == (denom == p["right"])


ASK = {
    "en": "Rows of `M` are true classes, columns predicted: ${{ table | tex }}$. IoU for `c = {{ c }}` is too {% if overshot %}high{% else %}low{% endif %}. Replace the denominator `n` with what?\n\n```python\n{{ code }}\n```",
    "vi": "Hàng là lớp thật, cột là dự đoán: `M` là ${{ table | tex }}$. IoU của lớp `c = {{ c }}` ra {% if overshot %}quá cao{% else %}quá thấp{% endif %}. Nên thay mẫu số `n` bằng gì?\n\n```python\n{{ code }}\n```",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`{{ opposite }}`", {"en": "{% if overshot %}That removes a count that has already been removed twice.{% else %}That adds the correct pixels for a third time.{% endif %}",
                          "vi": "{% if overshot %}Cách đó lại trừ số điểm ảnh đã bị trừ hai lần.{% else %}Cách đó cộng số điểm ảnh đúng thêm lần thứ ba.{% endif %}"}),
    ("`{{ outside }}`", {"en": "Correct predictions of the other class are outside both this row and this column.",
                          "vi": "Các dự đoán đúng của lớp kia nằm ngoài cả hàng lẫn cột đang xét."}),
]
WHY = {
    "en": "The correct pixels ({{ hit }}) are in both the row and the column. The code {% if overshot %}does not count them{% else %}counts them twice{% endif %}, the union counts them once: the denominator is {{ target }}, not {{ n }}, and the IoU is {{ iou | num }}.",
    "vi": "Các điểm ảnh đoán đúng ({{ hit }}) nằm ở cả hàng lẫn cột. Đoạn mã {% if overshot %}không đếm chúng lần nào{% else %}đếm chúng hai lần{% endif %}, còn phần hợp đếm một lần: mẫu số là {{ target }}, không phải {{ n }}, và IoU bằng {{ iou | num }}.",
}
HINTS = [
    {"en": "Which pixels make up the union?", "vi": "Phần hợp gồm những điểm ảnh nào?"},
    {"en": "How many times does `n` count the `hit` pixels?", "vi": "`n` đếm các điểm ảnh `hit` mấy lần?"},
]

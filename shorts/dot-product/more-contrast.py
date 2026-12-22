"""What making one descriptor longer does to the dot product, the lengths, the cosine and the distance."""
KIND = "multi"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 10


def make(rng):
    k, both = float(rng.choice([1.5, 2, 2.5, 3, 4, 5])), bool(rng.integers(2))  # both: q grows as c does
    dot, gap = "q \\cdot c", "\\lVert q - c \\rVert"
    return {"k": k, "kk": k * k, "both": both, "once": gap if both else dot, "other": dot if both else gap}


def check(p):
    import numpy as np

    rng, k = np.random.default_rng(0), p["k"]
    shown = {"q \\cdot c": lambda q, c: q @ c, "\\lVert q - c \\rVert": lambda q, c: np.linalg.norm(q - c)}  # by the text of the option
    length, square = lambda q, c: np.linalg.norm(c), lambda q, c: c @ c
    cosine = lambda q, c: q @ c / np.linalg.norm(q) / np.linalg.norm(c)  # noqa: E731
    pairs = [(rng.random(8), rng.random(8)) for _ in range(20)]
    after = lambda q: k * q if p["both"] else q  # noqa: E731
    grows = lambda m, by: all(np.isclose(m(after(q), k * c), by * m(q, c)) for q, c in pairs)  # noqa: E731
    assert grows(shown[p["once"]], k) and grows(length, k) and not grows(shown[p["other"]], k)
    assert grows(square, p["kk"]) and grows(cosine, 1) and k not in (1, p["kk"])  # as the slips say
    assert not p["both"] or grows(shown[p["other"]], p["kk"])


ASK = {
    "en": "{% if both %}Two image patches have the descriptors $q$ and $c$. More contrast makes each descriptor {{ k | num }} times as long. Their directions stay the same.{% else %}More contrast makes the descriptor $c$ of an image patch {{ k | num }} times as long. Its direction stays the same. Another descriptor $q$ does not change.{% endif %} Which numbers are always multiplied by exactly {{ k | num }}? Tick all.",
    "vi": "{% if both %}Hai mảng ảnh có bộ mô tả $q$ và $c$. Tăng độ tương phản làm mỗi bộ mô tả dài gấp {{ k | num }} lần, còn hướng giữ nguyên.{% else %}Tăng độ tương phản làm bộ mô tả $c$ của một mảng ảnh dài gấp {{ k | num }} lần, còn hướng giữ nguyên. Một bộ mô tả khác, $q$, không đổi.{% endif %} Những số nào luôn bằng đúng {{ k | num }} lần số cũ? Chọn tất cả.",
}
RIGHT = ["${{ once }}$", "$\\lVert c \\rVert$"]
WRONG = [
    ("$c \\cdot c$", {"en": "$c \\cdot c$ holds $c$ twice, so it becomes {{ kk | num }} times as large.", "vi": "$c \\cdot c$ chứa $c$ hai lần, nên nó lớn gấp {{ kk | num }} lần."}),
    ({"en": "the cosine similarity of $q$ and $c$", "vi": "độ tương đồng cosin của $q$ và $c$"}, {"en": "The cosine similarity does not change: it depends only on the angle.", "vi": "Độ tương đồng cosin không đổi: nó chỉ phụ thuộc vào góc."}),
    ("${{ other }}$", {
        "en": "{% if both %}$q \\cdot c$: both vectors bring the factor {{ k | num }}, so it becomes {{ kk | num }} times as large.{% else %}$\\lVert q - c \\rVert$: the tip of $c$ moves and that of $q$ does not, so the distance has no fixed factor.{% endif %}",
        "vi": "{% if both %}$q \\cdot c$: cả hai vectơ đều mang theo hệ số {{ k | num }}, nên nó lớn gấp {{ kk | num }} lần.{% else %}$\\lVert q - c \\rVert$: đầu mũi tên $c$ di chuyển còn đầu mũi tên $q$ đứng yên, nên khoảng cách không nhân lên theo một hệ số cố định.{% endif %}"}),
]
WHY = {
    "en": "{% if both %}The factor {{ k | num }} comes out of a length or a distance once, and out of $q \\cdot c$ twice.{% else %}The factor {{ k | num }} comes out of $q \\cdot c$ once and out of $\\lVert c \\rVert$ once.{% endif %} In the cosine {% if both %}all of them cancel{% else %}the two cancel{% endif %}, which is why matchers divide by the length.",
    "vi": "{% if both %}Hệ số {{ k | num }} đưa ra ngoài được một lần từ độ dài hay khoảng cách, và hai lần từ $q \\cdot c$. Trong cosin, các hệ số đó triệt tiêu hết.{% else %}Hệ số {{ k | num }} xuất hiện một lần trong $q \\cdot c$ và một lần trong $\\lVert c \\rVert$. Trong cosin, hai hệ số đó triệt tiêu nhau.{% endif %} Vì vậy các bộ so khớp mới chia cho độ dài.",
}
HINTS = [
    {"en": "Put ${{ k | num }}\\,c$ in place of $c${% if both %}, and ${{ k | num }}\\,q$ in place of $q$,{% endif %} in each one. How many times can ${{ k | num }}$ come out in front?",
     "vi": "Trong mỗi số, thay $c$ bằng ${{ k | num }}\\,c${% if both %} và $q$ bằng ${{ k | num }}\\,q${% endif %}. Có thể đưa ${{ k | num }}$ ra ngoài mấy lần?"},
    {"en": "Write the cosine as a fraction, then count every {{ k | num }}. {% if both %}Can it come out of ${{ k | num }}\\,q - {{ k | num }}\\,c${% else %}Can it come out of $q - {{ k | num }}\\,c${% endif %}?",
     "vi": "Viết cosin thành phân số, rồi đếm mọi số {{ k | num }}. {% if both %}Với ${{ k | num }}\\,q - {{ k | num }}\\,c${% else %}Với $q - {{ k | num }}\\,c${% endif %}, có đưa được nó ra ngoài không?"},
]

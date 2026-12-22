"""What making one descriptor longer does to the dot product, the lengths, the cosine and the distance."""
KIND = "multi"
SECONDS = 30
COMPOSER = "Opus 5.6"
COUNT = 10


def make(rng):
    k, both = float(rng.choice([1.5, 2, 2.5, 3, 4, 5])), bool(rng.integers(2))  # both: q grows as c does
    dot, gap = "q \\cdot c", "\\lVert q - c \\rVert"
    return {"k": k, "kk": k * k, "both": both, "once": gap if both else dot, "other": dot if both else gap}


def check(p):
    import numpy as np

    rng, k = np.random.default_rng(0), p["k"]
    measures = [lambda q, c: q @ c, lambda q, c: np.linalg.norm(q - c), lambda q, c: np.linalg.norm(c), lambda q, c: c @ c,
                lambda q, c: q @ c / np.linalg.norm(q) / np.linalg.norm(c)]
    pairs = [(rng.random(8), rng.random(8)) for _ in range(20)]
    after = lambda q: k * q if p["both"] else q  # noqa: E731
    assert [all(np.isclose(m(after(q), k * c), k * m(q, c)) for q, c in pairs) for m in measures] == [not p["both"], p["both"], True, False, False]


ASK = {
    "en": "More contrast makes {% if both %}the descriptors $q$ and $c$ of two image patches each{% else %}the descriptor $c$ of an image patch{% endif %} {{ k | num }} times as long. {% if both %}Their directions stay the same.{% else %}Its direction stays the same. Another descriptor $q$ does not change.{% endif %} Which numbers are always multiplied by exactly {{ k | num }}? Tick all.",
    "vi": "Tăng độ tương phản làm {% if both %}hai bộ mô tả $q$ và $c$ của hai mảng ảnh cùng dài gấp {{ k | num }} lần, còn hướng giữ nguyên.{% else %}bộ mô tả $c$ của một mảng ảnh dài gấp {{ k | num }} lần, còn hướng giữ nguyên. Một bộ mô tả khác, $q$, không đổi.{% endif %} Những số nào luôn bằng đúng {{ k | num }} lần số cũ? Chọn tất cả.",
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
    "en": "{% if both %}The factor {{ k | num }} comes out of a length or a distance once, and out of $q \\cdot c$ twice.{% else %}The factor {{ k | num }} comes out of the dot product once and out of the length once.{% endif %} In the cosine {% if both %}all of them cancel{% else %}the two cancel{% endif %}, which is why matchers divide by the length.",
    "vi": "{% if both %}Hệ số {{ k | num }} đưa ra ngoài được một lần từ độ dài hay khoảng cách, và hai lần từ $q \\cdot c$. Trong cosin, chúng triệt tiêu hết.{% else %}Hệ số {{ k | num }} xuất hiện một lần trong tích vô hướng và một lần trong độ dài. Trong cosin, hai hệ số đó triệt tiêu nhau.{% endif %} Vì vậy các bộ so khớp mới chia cho độ dài.",
}
HINTS = [
    {"en": "Put ${{ k | num }}\\,c$ in place of $c${% if both %}, and ${{ k | num }}\\,q$ in place of $q$,{% endif %} in each one. How many times can ${{ k | num }}$ come out in front?",
     "vi": "Trong mỗi số, thay $c$ bằng ${{ k | num }}\\,c${% if both %} và $q$ bằng ${{ k | num }}\\,q${% endif %}. Có thể đưa ${{ k | num }}$ ra ngoài mấy lần?"},
    {"en": "Write the cosine as a fraction, then count every {{ k | num }}. {% if both %}Can it come out of ${{ k | num }}\\,q - {{ k | num }}\\,c${% else %}Can it come out of $q - {{ k | num }}\\,c${% endif %}?",
     "vi": "Viết cosin thành phân số, rồi đếm mọi số {{ k | num }}. {% if both %}Với ${{ k | num }}\\,q - {{ k | num }}\\,c${% else %}Với $q - {{ k | num }}\\,c${% endif %}, có đưa được nó ra ngoài không?"},
]

"""What making one vector longer, or both, does to the dot product, the length, the cosine and the distance."""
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
    "en": "Two small images are kept as vectors $q$ and $c$ of their pixel values. More light makes every value in {% if both %}both{% else %}$c${% endif %} {{ k | num }} times as large{% if not both %}; $q$ stays as it was{% endif %}. Which numbers are always multiplied by exactly {{ k | num }}? Tick all.",
    "vi": "Hai ảnh nhỏ được lưu thành hai vectơ $q$ và $c$, mỗi phần tử là giá trị của một điểm ảnh. Ánh sáng mạnh hơn làm mọi phần tử của {% if both %}cả hai vectơ{% else %}$c${% endif %} lớn gấp {{ k | num }} lần{% if not both %}, còn $q$ giữ nguyên{% endif %}. Những số nào luôn bằng đúng {{ k | num }} lần số cũ? Chọn tất cả.",
}
RIGHT = ["${{ once }}$", "$\\lVert c \\rVert$"]
WRONG = [
    ("$c \\cdot c$", {"en": "$c \\cdot c$ holds $c$ twice, so it becomes {{ kk | num }} times as large.", "vi": "$c \\cdot c$ chứa $c$ hai lần, nên nó lớn gấp {{ kk | num }} lần."}),
    ({"en": "the cosine of the angle between $q$ and $c$", "vi": "cosin của góc giữa $q$ và $c$"}, {"en": "The cosine does not change: multiplying a vector by a positive number keeps its direction, so the angle stays the same.", "vi": "Cosin không đổi: nhân một vectơ với một số dương thì hướng của nó giữ nguyên, nên góc vẫn như cũ."}),
    ("${{ other }}$", {
        "en": "{% if both %}$q \\cdot c$: both vectors bring the factor {{ k | num }}, so it becomes {{ kk | num }} times as large.{% else %}$\\lVert q - c \\rVert$: the tip of $c$ moves and that of $q$ does not, so the distance has no fixed factor.{% endif %}",
        "vi": "{% if both %}$q \\cdot c$: cả hai vectơ đều mang theo hệ số {{ k | num }}, nên nó lớn gấp {{ kk | num }} lần.{% else %}$\\lVert q - c \\rVert$: đầu mũi tên $c$ di chuyển còn đầu mũi tên $q$ đứng yên, nên khoảng cách không nhân lên theo một hệ số cố định.{% endif %}"}),
]
WHY = {
    "en": "{% if both %}The factor {{ k | num }} comes out of a length or a distance once, and out of $q \\cdot c$ twice.{% else %}The factor {{ k | num }} comes out of $q \\cdot c$ once and out of $\\lVert c \\rVert$ once.{% endif %} The cosine is $q \\cdot c$ divided by both lengths, so there {% if both %}all of them cancel{% else %}the two cancel{% endif %}: it does not depend on the light.",
    "vi": "{% if both %}Hệ số {{ k | num }} đưa ra ngoài được một lần từ độ dài hay khoảng cách, và hai lần từ $q \\cdot c$.{% else %}Hệ số {{ k | num }} xuất hiện một lần trong $q \\cdot c$ và một lần trong $\\lVert c \\rVert$.{% endif %} Cosin bằng $q \\cdot c$ chia cho cả hai độ dài, nên {% if both %}các hệ số đó triệt tiêu hết{% else %}hai hệ số đó triệt tiêu nhau{% endif %}: cosin không phụ thuộc vào ánh sáng.",
}
HINTS = [
    {"en": "Put ${{ k | num }}\\,c$ in place of $c${% if both %}, and ${{ k | num }}\\,q$ in place of $q$,{% endif %} in each one. How many times can ${{ k | num }}$ come out in front?",
     "vi": "Trong mỗi số, thay $c$ bằng ${{ k | num }}\\,c${% if both %} và $q$ bằng ${{ k | num }}\\,q${% endif %}. Có thể đưa ${{ k | num }}$ ra ngoài mấy lần?"},
    {"en": "The cosine is $q \\cdot c$ divided by both lengths. Is the factor {{ k | num }} still there after the division? {% if both %}And can it come out of ${{ k | num }}\\,q - {{ k | num }}\\,c${% else %}And can it come out of $q - {{ k | num }}\\,c${% endif %}?",
     "vi": "Cosin bằng $q \\cdot c$ chia cho cả hai độ dài. Chia xong, hệ số {{ k | num }} có còn không? {% if both %}Còn với ${{ k | num }}\\,q - {{ k | num }}\\,c${% else %}Còn với $q - {{ k | num }}\\,c${% endif %}, có đưa được nó ra ngoài không?"},
]

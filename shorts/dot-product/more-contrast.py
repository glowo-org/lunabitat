"""What making one descriptor longer does to the dot product, the lengths, the cosine and the distance."""
KIND = "multi"
SECONDS = 30
COMPOSER = "Opus 5.6"
COUNT = 6


def make(rng):
    k = float(rng.choice([1.5, 2, 2.5, 3, 4, 5]))
    return {"k": k, "kk": k * k}


def check(p):
    import numpy as np

    rng, k = np.random.default_rng(0), p["k"]
    measures = [lambda q, c: q @ c, lambda q, c: np.linalg.norm(c), lambda q, c: c @ c,
                lambda q, c: q @ c / np.linalg.norm(q) / np.linalg.norm(c), lambda q, c: np.linalg.norm(q - c)]
    pairs = [(rng.random(8), rng.random(8)) for _ in range(20)]
    assert [all(np.isclose(m(q, k * c), k * m(q, c)) for q, c in pairs) for m in measures] == [True, True, False, False, False]


ASK = {
    "en": "More contrast makes the descriptor $c$ of an image patch {{ k | num }} times as long. Its direction stays the same. Another descriptor $q$ does not change. Which numbers are always multiplied by exactly {{ k | num }}? Tick all.",
    "vi": "Tăng độ tương phản làm bộ mô tả $c$ của một mảng ảnh dài gấp {{ k | num }} lần, còn hướng giữ nguyên. Một bộ mô tả khác, $q$, không đổi. Những số nào luôn được nhân lên đúng {{ k | num }} lần? Chọn tất cả.",
}
RIGHT = ["$q \\cdot c$", "$\\lVert c \\rVert$"]
WRONG = [
    ("$c \\cdot c$", {"en": "$c \\cdot c$ holds $c$ twice, so it becomes {{ kk | num }} times as large.", "vi": "$c \\cdot c$ chứa $c$ hai lần, nên nó lớn gấp {{ kk | num }} lần."}),
    ({"en": "the cosine similarity of $q$ and $c$", "vi": "độ tương đồng cosin của $q$ và $c$"}, {"en": "The cosine similarity does not change: it depends only on the angle.", "vi": "Độ tương đồng cosin không đổi: nó chỉ phụ thuộc vào góc."}),
    ("$\\lVert q - c \\rVert$", {"en": "$\\lVert q - c \\rVert$: the tip of $c$ moves and that of $q$ does not, so the distance has no fixed factor.", "vi": "$\\lVert q - c \\rVert$: đầu mũi tên $c$ di chuyển còn đầu mũi tên $q$ đứng yên, nên khoảng cách không nhân lên theo một hệ số cố định."}),
]
WHY = {
    "en": "The factor {{ k | num }} comes out of the dot product once and out of the length once. In the cosine the two cancel, which is why matchers divide by the length.",
    "vi": "Hệ số {{ k | num }} xuất hiện một lần trong tích vô hướng và một lần trong độ dài. Trong cosin, hai hệ số đó triệt tiêu nhau. Vì vậy các bộ so khớp mới chia cho độ dài.",
}
HINTS = [
    {"en": "Put ${{ k | num }}\\,c$ in place of $c$ in each one. How many times can ${{ k | num }}$ come out in front?",
     "vi": "Trong mỗi số, thay $c$ bằng ${{ k | num }}\\,c$. Có thể đưa ${{ k | num }}$ ra ngoài mấy lần?"},
    {"en": "Write the cosine as a fraction, then count every place where $c$ stands. In $q - c$, can the factor come out at all?",
     "vi": "Viết cosin thành phân số, rồi đếm mọi chỗ $c$ xuất hiện. Với $q - c$, có đưa được hệ số ra ngoài không?"},
]

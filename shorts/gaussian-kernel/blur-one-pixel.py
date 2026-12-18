"""One pixel blurred by a small Gaussian-like kernel."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        a, b, c = [int(v) for v in rng.choice([0, 4, 8, 12, 16, 20, 40, 60, 80, 100], 3)]
        total = a + 2 * b + c
        if total % 4 == 0 and len({a, b, c}) > 1 and total // 4 not in (b, 0) and (a + b + c) != 3 * (total // 4):
            return {"row": [a, b, c], "answer": total // 4, "total": total}


def check(p):
    import numpy as np

    k = np.array([1, 2, 1]) / 4
    assert np.isclose(k.sum(), 1) and np.isclose(k @ p["row"], p["answer"])


ASK = {
    "en": r"Three pixels in a row are $({{ row | join(', ') }})$. Blur them with the kernel $(1, 2, 1)$, normalised. What does the middle one become?",
    "vi": r"Ba điểm ảnh liền nhau là $({{ row | join(', ') }})$. Làm mờ chúng bằng kernel $(1, 2, 1)$ đã chuẩn hoá. Điểm ảnh ở giữa trở thành bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [("total", {"en": "The kernel is not normalised yet: divide by its sum, 4.", "vi": "Kernel chưa được chuẩn hoá: chia cho tổng của nó, là 4."})]
WHY = {
    "en": r"$\tfrac{1}{4}({{ row[0] }} + 2 \cdot {{ row[1] }} + {{ row[2] }}) = {{ answer }}$. Dividing by the sum of the weights keeps the brightness.",
    "vi": r"$\tfrac{1}{4}({{ row[0] }} + 2 \cdot {{ row[1] }} + {{ row[2] }}) = {{ answer }}$. Chia cho tổng các hệ số thì độ sáng được giữ nguyên.",
}
HINTS = [
    {"en": "Multiply each pixel by its weight and add.", "vi": "Nhân mỗi điểm ảnh với hệ số của nó rồi cộng lại."},
    {"en": "Normalised means: divide by the sum of the weights, $1 + 2 + 1$.", "vi": "Chuẩn hoá nghĩa là chia cho tổng các hệ số, $1 + 2 + 1$."},
]

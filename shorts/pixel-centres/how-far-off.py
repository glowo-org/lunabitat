"""The shift caused by forgetting the half pixel."""
KIND = "number"
SECONDS = 30
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8


def make(rng):
    s = int(rng.choice([3, 4, 5, 6, 8, 9, 10, 16]))
    return {"s": s, "answer": (s - 1) / 2, "half": 0.5, "full": s / 2}


def check(p):
    right = [(i + 0.5) * p["s"] - 0.5 for i in range(5)]
    assert all(abs(x - i * p["s"] - p["answer"]) < 1e-12 for i, x in enumerate(right))


ASK = {
    "en": "You shrink an image {{ s }} times and read the input at $i \\cdot {{ s }}$ instead of $(i + 0.5) \\cdot {{ s }} - 0.5$. By how many input pixels are you off?",
    "vi": "Bạn thu nhỏ ảnh {{ s }} lần và đọc ảnh vào tại $i \\cdot {{ s }}$ thay vì $(i + 0.5) \\cdot {{ s }} - 0.5$. Bạn bị lệch bao nhiêu điểm ảnh của ảnh vào?",
}
ANSWER = "answer"
SLIPS = [
    ("half", {"en": "The first 0.5 is half an output pixel: it gets scaled too.", "vi": "Số 0.5 đầu tiên là nửa điểm ảnh của ảnh ra: nó cũng được nhân tỉ lệ."}),
    ("full", {"en": "Do not forget the $-0.5$ at the end.", "vi": "Đừng quên $-0.5$ ở cuối."}),
]
WHY = {
    "en": r"The difference is $0.5 \cdot {{ s }} - 0.5 = {{ answer | num }}$, the same for every pixel. So the whole image shifts, and more the more you shrink.",
    "vi": r"Hiệu là $0.5 \cdot {{ s }} - 0.5 = {{ answer | num }}$, như nhau với mọi điểm ảnh. Nên cả ảnh bị dịch đi, và thu nhỏ càng nhiều thì dịch càng xa.",
}
HINTS = [
    {"en": "Subtract one formula from the other. The $i$ cancels.", "vi": "Lấy công thức này trừ công thức kia. $i$ triệt tiêu."},
    {"en": "What is left is $0.5 \\cdot {{ s }} - 0.5$.", "vi": "Còn lại là $0.5 \\cdot {{ s }} - 0.5$."},
]

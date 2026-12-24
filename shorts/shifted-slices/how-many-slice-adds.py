"""Count whole-slice additions rather than individual pixel additions."""
KIND = "number"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    k = int(rng.choice([3, 5, 7, 9]))
    h, w = rng.choice(range(10, 15), 2, replace=False).tolist()
    return {"k": k, "h": h, "w": w, "answer": k ** 2, "pixels": h * w}


def check(p):
    import numpy as np

    visits = list(np.ndindex((p["k"], p["k"])))
    assert len(visits) == p["answer"] and len(visits) != p["pixels"]


ASK = {
    "en": "Filter an image of shape {{ h }} × {{ w }}. The code adds one weighted image slice for each entry of a {{ k }} × {{ k }} kernel. How many whole-slice additions does it make?",
    "vi": "Lọc ảnh {{ h }} × {{ w }}. Với mỗi ô của nhân lọc {{ k }} × {{ k }}, mã cộng một lát cắt của ảnh đã nhân trọng số. Có bao nhiêu lần cộng cả lát cắt?",
}
ANSWER = "answer"
SLIPS = [
    ("k", {"en": "That counts only one row or column of the kernel.", "vi": "Đó mới là số ô trong một hàng hoặc một cột của nhân lọc."}),
    ("pixels", {"en": "That counts image pixels. Each addition works on a whole slice and corresponds to one kernel entry.", "vi": "Đó là số điểm ảnh. Mỗi phép cộng xử lý cả một lát cắt và ứng với một ô của nhân lọc."}),
]
WHY = {
    "en": "Visit {{ k }} rows of {{ k }} kernel entries. That is {{ k }} × {{ k }} = {{ answer }} slice additions.",
    "vi": "Duyệt {{ k }} hàng của nhân lọc, mỗi hàng có {{ k }} ô. Vậy có {{ k }} × {{ k }} = {{ answer }} lần cộng lát cắt.",
}
HINTS = [
    {"en": "What does the loop walk over?", "vi": "Vòng lặp đi qua những gì?"},
]

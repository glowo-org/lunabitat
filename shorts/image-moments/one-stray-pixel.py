"""How far one stray pixel pulls the centroid of a small dot."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    n, pull = int(rng.choice([4, 9, 19])), int(rng.choice([1, 2, 3, 4, 5]))
    at = int(rng.choice([10, 20, 30, 40]))
    far = at + pull * (n + 1)
    return {"n": n, "at": at, "far": far, "away": far - at, "all": n + 1, "pull": pull, "answer": at + pull, "halfway": (at + far) / 2}


def check(p):
    import numpy as np

    # a dot whose columns average to `at`, then the stray pixel
    columns = p["at"] + np.arange(p["n"]) - (p["n"] - 1) / 2
    assert columns.mean() == p["at"]
    assert abs(np.append(columns, p["far"]).mean() - p["answer"]) < 1e-9


ASK = {
    "en": "In a mask, a dot of {{ n }} white pixels has its centroid in column {{ at }}. Noise adds one more white pixel, in column {{ far }}. In which column is the centroid of all white pixels now?",
    "vi": "Trong một mask, một chấm gồm {{ n }} điểm ảnh trắng có trọng tâm (centroid) ở cột {{ at }}. Nhiễu thêm vào một điểm ảnh trắng nữa, ở cột {{ far }}. Giờ trọng tâm của mọi điểm ảnh trắng nằm ở cột nào?",
}
ANSWER = "answer"
SLIPS = [
    ("halfway", {"en": "Halfway would give the one pixel as much weight as the whole dot. Every pixel counts once.", "vi": "Lấy điểm chính giữa là cho một điểm ảnh nặng bằng cả chấm. Mỗi điểm ảnh chỉ được tính một lần."}),
    ("at", {"en": "One pixel is enough to move a mean, and this one is {{ away }} columns away.", "vi": "Chỉ một điểm ảnh cũng đủ kéo trung bình đi, mà điểm này ở cách {{ away }} cột."}),
]
WHY = {
    "en": r"The new pixel is {{ away }} columns away and is one of {{ all }} pixels. So it pulls the centroid by $\tfrac{ {{ away }} }{ {{ all }} } = {{ pull }}$.",
    "vi": r"Điểm mới cách trọng tâm cũ {{ away }} cột và là một trong {{ all }} điểm ảnh. Nên nó kéo trọng tâm đi $\tfrac{ {{ away }} }{ {{ all }} } = {{ pull }}$ cột.",
}
HINTS = [
    {"en": "{{ n }} pixels against one.", "vi": "{{ n }} điểm ảnh chọi một."},
    {"en": "Its distance is shared among how many pixels?", "vi": "Độ lệch của nó được chia cho bao nhiêu điểm ảnh?"},
]

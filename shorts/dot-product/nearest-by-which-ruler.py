"""Compare rankings by raw dot product and cosine similarity."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    lengths = [2, 4]
    dots = [int(rng.choice([1, 2])), int(rng.choice([1, 2, 3, 4]))]
    while dots[0] == dots[1] or dots[0] * lengths[1] == dots[1] * lengths[0]:
        dots = [int(rng.choice([1, 2])), int(rng.choice([1, 2, 3, 4]))]
    if rng.integers(2):
        lengths.reverse()
        dots.reverse()
    raw = "AB"[dots.index(max(dots))]
    cosines = [d / n for d, n in zip(dots, lengths)]
    cosine = "AB"[cosines.index(max(cosines))]
    return {"lengths": lengths, "dots": dots, "raw": raw, "cos": cosine,
            "cosines": cosines, "other_raw": "B" if raw == "A" else "A",
            "other_cos": "B" if cosine == "A" else "A"}


def check(p):
    import numpy as np

    q = np.array([1, 0])
    dot, length = np.array(p["dots"]), np.array(p["lengths"])
    vectors = np.column_stack((dot, np.sqrt(length ** 2 - dot ** 2)))
    assert np.allclose(np.linalg.norm(vectors, axis=1), length)
    assert "AB"[np.argmax(vectors @ q)] == p["raw"]
    headings = np.arctan2(vectors[:, 1], vectors[:, 0])
    assert "AB"[np.argmin(headings)] == p["cos"]


ASK = {
    "en": "A query vector $q$ has length 1. Candidate A has length {{ lengths[0] }} and dot product {{ dots[0] }} with $q$. B has length {{ lengths[1] }} and dot product {{ dots[1] }}. Who wins by largest dot product, then by largest cosine similarity?",
    "vi": "Vectơ truy vấn $q$ có độ dài 1. Ứng viên A dài {{ lengths[0] }}, có tích vô hướng với $q$ là {{ dots[0] }}. B dài {{ lengths[1] }}, tích vô hướng là {{ dots[1] }}. Ai thắng theo tích vô hướng lớn nhất, rồi theo độ tương đồng cosin lớn nhất?",
}
RIGHT = "{{ raw }}, {{ cos }}"
WRONG = [
    ("{{ raw }}, {{ other_cos }}", {"en": "The second ranking needs the dot product divided by the candidate's length.", "vi": "Để xếp hạng lần hai, cần chia tích vô hướng cho độ dài của ứng viên."}),
    ("{{ other_raw }}, {{ cos }}", {"en": "The first ranking uses the raw dot products. {{ raw }} has the larger one.", "vi": "Lần xếp hạng đầu dùng trực tiếp tích vô hướng. {{ raw }} có tích lớn hơn."}),
    ("{{ other_raw }}, {{ other_cos }}", {"en": "The first winner has the larger dot product. The second has the larger dot product per unit of length.", "vi": "Ở mỗi lần xếp hạng, chọn giá trị lớn hơn. Chỉ khi tính cosin mới chia cho độ dài."}),
]
WHY = {
    "en": "{{ raw }} has the larger dot product. With $q$ of length 1, the cosines are {{ cosines[0] | num }} for A and {{ cosines[1] | num }} for B, so {{ cos }} wins by cosine.",
    "vi": "{{ raw }} có tích vô hướng lớn hơn. Vì $q$ dài 1, cosin của A là {{ cosines[0] | num }} và của B là {{ cosines[1] | num }}, nên {{ cos }} thắng theo cosin.",
}


HINTS = [
    {"en": "Vector lengths in the cosine formula.", "vi": "Độ dài vectơ trong công thức cosin."},
]

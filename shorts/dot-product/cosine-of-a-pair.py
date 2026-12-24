"""The cosine similarity of two short vectors whose lengths are whole numbers."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    import math
    from itertools import product

    wanted = float(rng.choice([-0.8, -0.6, -0.5, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]))  # or nearly every pair gives 0.5
    whole = {}  # the vectors of 2 and of 4 entries whose length is 2 to 6
    for v in [*product(range(-4, 6), repeat=2), *product(range(-1, 6), repeat=4)]:
        size = math.isqrt(sum(x * x for x in v))
        if 2 <= size <= 6 and size * size == sum(x * x for x in v):
            whole.setdefault(len(v), []).append((list(v), size))
    while True:
        some = whole[int(rng.choice([2, 4]))]
        (a, la), (b, lb) = [some[int(k)] for k in rng.integers(len(some), size=2)]
        dot = sum(x * y for x, y in zip(a, b))
        if la * lb > 30 or abs(dot - wanted * la * lb) > 1e-9:
            continue
        half = dot / la
        if sum(v != 0 for v in a + b) >= 3 and abs(half * 20 - round(half * 20)) < 1e-9 and len({wanted, round(half, 2), float(dot)}) == 3:
            return {"a": a, "b": b, "la": la, "lb": lb, "dot": dot, "cos": wanted, "half": round(half, 2)}


def check(p):
    import numpy as np

    # scale both to length 1 first: what is left of the dot product is the cosine
    a, b = np.array(p["a"], float), np.array(p["b"], float)
    assert np.isclose((a / np.linalg.norm(a)) @ (b / np.linalg.norm(b)), p["cos"])


ASK = {
    "en": "The cosine similarity of two vectors is the cosine of the angle between them. What is it for $a = ({{ a | join(', ') }})$ and $b = ({{ b | join(', ') }})$?",
    "vi": "Độ tương đồng cosin của hai vectơ là cosin của góc giữa chúng. Với $a = ({{ a | join(', ') }})$ và $b = ({{ b | join(', ') }})$, nó bằng bao nhiêu?",
}
ANSWER = "cos"
SLIPS = [
    ("dot", {"en": "That is the dot product. Divide it by both lengths.", "vi": "Đó là tích vô hướng. Hãy chia nó cho cả hai độ dài."}),
    ("half", {"en": "You divided by the length of $a$ only. Divide by the length of $b$ too.", "vi": "Bạn mới chia cho độ dài của $a$. Còn phải chia cho độ dài của $b$ nữa."}),
]
WHY = {
    "en": "$a \\cdot b = {{ dot }}$, and the lengths are {{ la }} and {{ lb }}. So the cosine is ${{ dot }} / ({{ la }} \\cdot {{ lb }}) = {{ cos | num }}$. It always lies between $-1$ and $1$.",
    "vi": "$a \\cdot b = {{ dot }}$, và hai độ dài là {{ la }} và {{ lb }}. Vậy cosin bằng ${{ dot }} / ({{ la }} \\cdot {{ lb }}) = {{ cos | num }}$. Số này luôn nằm giữa $-1$ và $1$.",
}
HINTS = [
    {"en": "The cosine is the dot product divided by both lengths. Work out those three numbers first.",
     "vi": "Cosin bằng tích vô hướng chia cho cả hai độ dài. Hãy tính ba số đó trước."},
    {"en": "$a \\cdot b = {{ dot }}$ and $\\lVert a \\rVert = {{ la }}$. The length of $b$ is the square root of $b \\cdot b$.",
     "vi": "$a \\cdot b = {{ dot }}$ và $\\lVert a \\rVert = {{ la }}$. Độ dài của $b$ là căn bậc hai của $b \\cdot b$."},
]

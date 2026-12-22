"""The sign of the dot product tells on which side of a right angle two vectors are."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        a = [int(v) for v in rng.choice([-3, -2, -1, 1, 2, 3], 3)]
        if len({v > 0 for v in a}) < 2:
            continue
        found = {"wide": [], "square": [], "narrow": []}
        for _ in range(60):
            b = [int(v) for v in rng.integers(-3, 4, 3)]
            dot = sum(x * y for x, y in zip(a, b))
            if not any(v < 0 for v in b) or not any(v > 0 for v in b) or b in (a, [-v for v in a]):
                continue  # every option has both signs, so the signs of its entries say nothing
            kind = "square" if dot == 0 else "wide" if -9 <= dot <= -2 else "narrow" if 2 <= dot <= 9 else None
            if kind and b not in found[kind]:
                found[kind].append(b)
        if len(found["wide"]) >= 2 and found["square"] and found["narrow"]:
            square, narrow = found["square"][0], found["narrow"][0]
            return {"a": a, "wide": found["wide"][:2], "square": square, "narrow": narrow, "dot": sum(x * y for x, y in zip(a, narrow))}


def check(p):
    import numpy as np

    a = np.array(p["a"], float)
    degrees = lambda b: np.degrees(np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b)))  # noqa: E731
    assert all(degrees(b) > 91 for b in p["wide"])
    assert abs(degrees(p["square"]) - 90) < 1e-6 and degrees(p["narrow"]) < 89


ASK = {
    "en": "Which of these vectors make an angle of more than $90^\\circ$ with $a = ({{ a | join(', ') }})$? Tick all.",
    "vi": "Những vectơ nào tạo với $a = ({{ a | join(', ') }})$ một góc lớn hơn $90^\\circ$? Chọn tất cả.",
}
RIGHT = ["$({{ wide[0] | join(', ') }})$", "$({{ wide[1] | join(', ') }})$"]
WRONG = [
    ("$({{ square | join(', ') }})$", {"en": "$({{ square | join(', ') }})$: its dot product with $a$ is 0, so the angle is exactly $90^\\circ$.", "vi": "$({{ square | join(', ') }})$: tích vô hướng của nó với $a$ bằng 0, nên góc đúng bằng $90^\\circ$."}),
    ("$({{ narrow | join(', ') }})$", {"en": "$({{ narrow | join(', ') }})$: its dot product with $a$ is {{ dot }}. That is positive, so the angle is less than $90^\\circ$.", "vi": "$({{ narrow | join(', ') }})$: tích vô hướng của nó với $a$ bằng {{ dot }}. Số này dương, nên góc nhỏ hơn $90^\\circ$."}),
]
WHY = {
    "en": "The dot product has the sign of the cosine: positive below $90^\\circ$, 0 at $90^\\circ$, negative above. You only need its sign, not the lengths.",
    "vi": "Tích vô hướng cùng dấu với cosin của góc: dương khi góc nhỏ hơn $90^\\circ$, bằng 0 khi góc là $90^\\circ$, âm khi góc lớn hơn. Chỉ cần xem dấu, không cần tính độ dài.",
}
HINTS = [
    {"en": "You do not need the angle itself. What does the dot product with $a$ tell you about it?",
     "vi": "Không cần tính ra góc. Tích vô hướng với $a$ cho bạn biết gì về góc đó?"},
    {"en": "Past a right angle the cosine is negative, and so is the dot product. Compute it with $a$ for each vector.",
     "vi": "Góc lớn hơn góc vuông thì cosin âm, và tích vô hướng cũng âm. Hãy tính tích của từng vectơ với $a$."},
]

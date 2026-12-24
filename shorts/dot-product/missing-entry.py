"""The entry that puts two vectors at a right angle."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        a = [int(v) for v in rng.choice([-4, -3, -2, -1, 1, 2, 3, 4], 3)]
        b = [int(v) for v in rng.integers(-4, 5, 3)]
        k = int(rng.integers(3))
        rest = sum(a[i] * b[i] for i in range(3) if i != k)
        if abs(a[k]) == 1 or rest == 0 or rest % a[k] or 0 in (b[i] for i in range(3) if i != k):
            continue
        t = -rest // a[k]
        if len({t, -t, -rest, rest}) == 4 and abs(t) <= 6:
            shown = [str(v) if i != k else "t" for i, v in enumerate(b)]
            return {"a": a, "b": shown, "k": k, "ak": a[k], "rest": rest, "t": t, "flipped": -t, "undivided": -rest}


def check(p):
    import numpy as np

    at = lambda t: np.array(p["a"]) @ [t if v == "t" else int(v) for v in p["b"]]  # noqa: E731
    assert [t for t in range(-50, 51) if at(t) == 0] == [p["t"]]


ASK = {
    "en": "$a = ({{ a | join(', ') }})$ and $b = ({{ b | join(', ') }})$ are at a right angle. What is $t$?",
    "vi": "$a = ({{ a | join(', ') }})$ và $b = ({{ b | join(', ') }})$ vuông góc với nhau. $t$ bằng bao nhiêu?",
}
ANSWER = "t"
SLIPS = [
    ("flipped", {"en": "Check the sign: the three products have to add up to 0.", "vi": "Xem lại dấu: ba tích phải cộng lại bằng 0."}),
    ("undivided", {"en": "That is what the product $({{ ak }})\\,t$ must be. Divide by ${{ ak }}$ to get $t$.", "vi": "Đó là giá trị mà tích $({{ ak }})\\,t$ phải có. Chia cho ${{ ak }}$ để được $t$."}),
]
WHY = {
    "en": "A right angle means a dot product of 0. The other two products add up to ${{ rest }}$, so $({{ ak }})\\,t$ must be ${{ undivided }}$, and $t = {{ t }}$.",
    "vi": "Vuông góc nghĩa là tích vô hướng bằng 0. Hai tích kia cộng lại bằng ${{ rest }}$, nên $({{ ak }})\\,t$ phải bằng ${{ undivided }}$, và $t = {{ t }}$.",
}
HINTS = [
    {"en": "Right angle: what is $a \\cdot b$?", "vi": "Góc vuông: $a \\cdot b$ bằng mấy?"},
]

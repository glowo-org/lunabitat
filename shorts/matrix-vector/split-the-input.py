"""Linearity: the image of a combination from the images of its parts."""
ALSO = ["linear-combination"]
KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        Au, Av = [[int(t) for t in r] for r in rng.integers(-3, 5, (2, 2))]
        c, d = int(rng.choice([2, 3])), int(rng.choice([-1, 1, -2]))
        at = lambda x, y: [x * a + y * b for a, b in zip(Au, Av)]  # noqa: E731
        out = [at(c, d), at(1, 1), at(d, c), at(c, -d)]
        if len({tuple(o) for o in out}) == 4 and Au[0] * Av[1] != Au[1] * Av[0]:
            return {"Au": Au, "Av": Av, "c": c, "d": d, "out": out}


def check(p):
    import numpy as np

    # a matrix that does this to u = (1, 0), v = (1, 1), then the product itself
    u, v = np.array([1, 0]), np.array([1, 1])
    A = np.stack([p["Au"], np.subtract(p["Av"], p["Au"])], 1)
    y = (A @ (p["c"] * u + p["d"] * v)).tolist()
    assert [o == y for o in p["out"]] == [True, False, False, False]


ASK = {
    "en": r"$Au = {{ Au | tex }}$ and $Av = {{ Av | tex }}$. What is $A({{ c }}u {{ '+' if d > 0 else '-' }} {{ '' if d in (1, -1) else d | abs }}v)$?",
    "vi": r"$Au = {{ Au | tex }}$ và $Av = {{ Av | tex }}$. $A({{ c }}u {{ '+' if d > 0 else '-' }} {{ '' if d in (1, -1) else d | abs }}v)$ bằng bao nhiêu?",
}
RIGHT = "${{ out[0] | tex }}$"
WRONG = [
    ("${{ out[1] | tex }}$", {"en": "That is $Au + Av$: the weights are missing.", "vi": "Đó là $Au + Av$: thiếu các hệ số."}),
    ("${{ out[2] | tex }}$", {"en": "The weights changed places.", "vi": "Hai hệ số bị đổi chỗ."}),
    ("${{ out[3] | tex }}$", {"en": "Check the sign in front of $v$.", "vi": "Xem lại dấu trước $v$."}),
]
WHY = {
    "en": r"You do not need $A$. It keeps combinations, so use the same weights on the results: ${{ c }}\,Au {{ '+' if d > 0 else '-' }} {{ '' if d in (1, -1) else d | abs }}\,Av$.",
    "vi": r"Bạn không cần biết $A$. Nó giữ nguyên các tổ hợp, nên dùng đúng các hệ số đó cho kết quả: ${{ c }}\,Au {{ '+' if d > 0 else '-' }} {{ '' if d in (1, -1) else d | abs }}\,Av$.",
}

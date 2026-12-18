"""Linearity: an entry of the image of a combination, from the images of its parts."""
from shorts import mix

KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        Au, Av = [[int(t) for t in r] for r in rng.integers(-3, 5, (2, 2))]
        c, d = int(rng.choice([2, 3])), int(rng.choice([-1, 1, -2]))
        i = int(rng.integers(2))
        at = lambda x, y: x * Au[i] + y * Av[i]  # noqa: E731
        y, plain, swapped, sign = at(c, d), at(1, 1), at(d, c), at(c, -d)
        if len({y, plain, swapped, sign}) == 4 and Au[0] * Av[1] != Au[1] * Av[0]:
            return {"Au": Au, "Av": Av, "c": c, "d": d, "i": i + 1, "input": mix((c, "u"), (d, "v")), "output": mix((c, "Au"), (d, "Av")),
                    "y": y, "plain": plain, "swapped": swapped, "sign": sign}


def check(p):
    import numpy as np

    # a matrix that does this to u = (1, 0), v = (1, 1), then the product itself
    u, v = np.array([1, 0]), np.array([1, 1])
    A = np.stack([p["Au"], np.subtract(p["Av"], p["Au"])], 1)
    assert (A @ (p["c"] * u + p["d"] * v))[p["i"] - 1] == p["y"]


ASK = {
    "en": r"$Au = {{ Au | tex }}$ and $Av = {{ Av | tex }}$. What is the {% if i == 1 %}first{% else %}second{% endif %} entry of $A({{ input }})$?",
    "vi": r"$Au = {{ Au | tex }}$ và $Av = {{ Av | tex }}$. Phần tử thứ {% if i == 1 %}nhất{% else %}hai{% endif %} của $A({{ input }})$ bằng bao nhiêu?",
}
ANSWER = "y"
SLIPS = [
    ("plain", {"en": "That is $Au + Av$: the weights are missing.", "vi": "Đó là $Au + Av$: thiếu các hệ số."}),
    ("swapped", {"en": "The weights changed places.", "vi": "Hai hệ số bị đổi chỗ."}),
    ("sign", {"en": "Check the sign in front of $v$.", "vi": "Xem lại dấu trước $v$."}),
]
WHY = {
    "en": r"You do not need $A$. It keeps combinations, so the same weights work on the results: ${{ output }}$.",
    "vi": r"Bạn không cần biết $A$. Nó giữ nguyên các tổ hợp, nên dùng đúng các hệ số đó cho kết quả: ${{ output }}$.",
}
HINTS = [
    {"en": "You do not need to know $A$. What does a matrix do with a combination of $u$ and $v$?", "vi": "Bạn không cần biết $A$. Ma trận làm gì với một tổ hợp của $u$ và $v$?"},
    {"en": "The weights stay the same: $A({{ input }}) = {{ output }}$. Now use only the {{ 'first' if i == 1 else 'second' }} entries.", "vi": "Các hệ số được giữ nguyên: $A({{ input }}) = {{ output }}$. Giờ chỉ cần dùng các phần tử thứ {{ 'nhất' if i == 1 else 'hai' }}."},
]

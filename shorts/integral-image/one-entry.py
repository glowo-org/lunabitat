"""One entry of the integral image of a small image."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        image = [[int(v) for v in r] for r in rng.integers(0, 6, (3, 3))]
        y, x = [(1, 2), (2, 1), (2, 2), (2, 3), (3, 2), (1, 3), (3, 1)][int(rng.integers(7))]
        total = lambda a, b: sum(sum(r[:b]) for r in image[:a])  # noqa: E731
        answer, late = total(y, x), total(min(y + 1, 3), min(x + 1, 3))
        if answer != late and answer != image[y - 1][x - 1] != late:
            return {"image": image, "y": y, "x": x, "answer": answer, "late": late, "pixel": image[y - 1][x - 1]}


def check(p):
    import numpy as np

    S = np.zeros((4, 4))
    S[1:, 1:] = np.cumsum(np.cumsum(p["image"], 0), 1)
    assert S[p["y"], p["x"]] == p["answer"]


ASK = {
    "en": r"$\text{image} = {{ image | tex }}$. Its integral image $S$ starts with a row and a column of zeros. What is $S[{{ y }}, {{ x }}]$?",
    "vi": r"$\text{image} = {{ image | tex }}$. Ảnh tích phân $S$ của nó bắt đầu bằng một hàng và một cột toàn số 0. $S[{{ y }}, {{ x }}]$ bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("late", {"en": "That includes one row and one column too many. Row {{ y }} and column {{ x }} of the image are not in it.", "vi": "Cách đó tính thừa một hàng và một cột. Hàng {{ y }} và cột {{ x }} của ảnh không nằm trong tổng."}),
    ("pixel", {"en": "That is one pixel. $S$ holds the sum of everything above and to the left.", "vi": "Đó là một điểm ảnh. $S$ giữ tổng của mọi thứ ở phía trên và bên trái."}),
]
WHY = {
    "en": "$S[{{ y }}, {{ x }}]$ adds up the first {{ y }} row{{ 's' if y > 1 }} and the first {{ x }} column{{ 's' if x > 1 }}: `image[:{{ y }}, :{{ x }}]`.",
    "vi": "$S[{{ y }}, {{ x }}]$ cộng {{ y }} hàng đầu và {{ x }} cột đầu: `image[:{{ y }}, :{{ x }}]`.",
}

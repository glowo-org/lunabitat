"""One entry of the integral image of a small image."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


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
    ("late", {"en": "That goes too far: {% if y < 3 %}row {{ y }}{% endif %}{% if y < 3 and x < 3 %} and {% endif %}{% if x < 3 %}column {{ x }}{% endif %} of the image {{ 'are' if y < 3 and x < 3 else 'is' }} not in it.", "vi": "Cách đó tính thừa: {% if y < 3 %}hàng {{ y }}{% endif %}{% if y < 3 and x < 3 %} và {% endif %}{% if x < 3 %}cột {{ x }}{% endif %} của ảnh không nằm trong tổng."}),
    ("pixel", {"en": "That is one pixel. $S$ holds the sum of everything above and to the left.", "vi": "Đó là một điểm ảnh. $S$ giữ tổng của mọi thứ ở phía trên và bên trái."}),
]
WHY = {
    "en": "$S[{{ y }}, {{ x }}]$ adds up the first {{ y ~ ' rows' if y > 1 else 'row' }} and the first {{ x ~ ' columns' if x > 1 else 'column' }}: `image[:{{ y }}, :{{ x }}]`.",
    "vi": "$S[{{ y }}, {{ x }}]$ cộng {{ y }} hàng đầu và {{ x }} cột đầu: `image[:{{ y }}, :{{ x }}]`.",
}
HINTS = [
    {"en": "Row 0 and column 0 of $S$ stand for no pixels at all. So how many rows and columns of the image are inside $S[{{ y }}, {{ x }}]$?", "vi": "Hàng 0 và cột 0 của $S$ chưa gồm điểm ảnh nào. Vậy $S[{{ y }}, {{ x }}]$ gồm bao nhiêu hàng và bao nhiêu cột của ảnh?"},
    {"en": "Mark the first {{ y ~ ' rows' if y > 1 else 'row' }} and the first {{ x ~ ' columns' if x > 1 else 'column' }} of the image. Add up the pixels that lie in both.", "vi": "Đánh dấu {{ y ~ ' hàng đầu' if y > 1 else 'hàng đầu tiên' }} và {{ x ~ ' cột đầu' if x > 1 else 'cột đầu tiên' }} của ảnh. Cộng các điểm ảnh nằm trong cả hai phần đó."},
]

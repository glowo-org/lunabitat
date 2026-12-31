"""A rectangle sum from its four corners in the table."""
KIND = "number"
SECONDS = 20
SEED = "integral-image/rectangle-sum"
COMPOSER = "Opus 5.5"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    while True:
        a, b, c, d = [int(v) for v in rng.integers(2, 13, 4)]  # sums above-left, above, left, and the rectangle
        S = {"tl": a, "tr": a + b, "bl": a + c, "br": a + b + c + d}
        twice, all_off = S["br"] - S["tr"] - S["bl"], S["br"] - S["tr"] - S["bl"] - S["tl"]
        if len({d, twice, all_off, S["br"]}) == 4:
            return {**S, "answer": d, "twice": twice, "all_off": all_off}


def check(p):
    import numpy as np

    # one pixel per region: a 2x2 image with this table
    S = np.array([[0, 0, 0], [0, p["tl"], p["tr"]], [0, p["bl"], p["br"]]])
    image = np.diff(np.diff(S, axis=0), axis=1)
    assert image[1, 1] == p["answer"]


ASK = {
    "en": "$S$ is the integral image of `image`, with an extra zero row on top and an extra zero column on the left. Here $S[y_1, x_1] = {{ br }}$, $S[y_0, x_1] = {{ tr }}$, $S[y_1, x_0] = {{ bl }}$ and $S[y_0, x_0] = {{ tl }}$. What is the sum of `image[y0:y1, x0:x1]`?",
    "vi": "$S$ là ảnh tích phân của `image`, có thêm một hàng 0 ở trên cùng và một cột 0 ở bên trái. Biết $S[y_1, x_1] = {{ br }}$, $S[y_0, x_1] = {{ tr }}$, $S[y_1, x_0] = {{ bl }}$ và $S[y_0, x_0] = {{ tl }}$. Tổng của `image[y0:y1, x0:x1]` là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("twice", {"en": "The corner above and to the left went away twice: add $S[y_0, x_0]$ back.", "vi": "Góc trên bên trái bị trừ hai lần: cộng $S[y_0, x_0]$ trở lại."}),
    ("all_off", {"en": "$S[y_0, x_0]$ is added back, not taken away.", "vi": "$S[y_0, x_0]$ được cộng trở lại, không phải trừ đi."}),
]
WHY = {
    "en": "${{ br }} - {{ tr }} - {{ bl }} + {{ tl }} = {{ answer }}$. Taking off the strip above and the strip on the left removes their common corner twice, so it comes back once.",
    "vi": "${{ br }} - {{ tr }} - {{ bl }} + {{ tl }} = {{ answer }}$. Bỏ dải phía trên và dải bên trái thì góc chung của chúng bị trừ hai lần, nên phải cộng lại một lần.",
}


HINTS = [
    {"en": "The region behind each corner sum.", "vi": "Vùng ảnh ứng với mỗi tổng ở góc."},
    {"en": "The part shared by the two strips.", "vi": "Phần chung của hai dải."},
]

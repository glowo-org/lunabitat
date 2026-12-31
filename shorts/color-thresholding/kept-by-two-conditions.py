"""Which pixels pass a rule that asks for bright and for red."""
KIND = "multi"
SECONDS = 25
SEED = "color-segmentation/kept-by-two-conditions"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    low = lambda: int(rng.integers(0, 4))  # noqa: E731
    reds = []
    while len(reds) < 2:
        c = [int(rng.integers(9, 11)), low(), low()]
        if c not in reds:
            reds.append(c)
    white = [int(v) for v in rng.integers(9, 11, 3)]
    dark = [7, int(rng.integers(0, 2)), int(rng.integers(0, 2))]
    mixed = [int(rng.integers(9, 11)), int(rng.integers(5, 7)), low()]
    if rng.integers(2):  # yellowish or pinkish: one other channel is high
        mixed = [mixed[0], mixed[2], mixed[1]]
    tenths = lambda c: [v / 10 for v in c]  # noqa: E731
    return {"right": [tenths(c) for c in reds], "wrong": [tenths(c) for c in (white, dark, mixed)], "near": max(mixed[1:]) / 10}


def check(p):
    import numpy as np

    c = np.array(p["right"] + p["wrong"])
    bright, red = c[:, 0] > 0.8, ((c[:, :1] - c[:, 1:]) > 0.5 + 1e-9).all(1)
    assert (bright & red).tolist() == [True, True, False, False, False]
    assert bright.tolist()[2:] == [True, False, True] and red.tolist()[2:] == [False, True, False]


def rgb(name):
    return "$({{ %s | map('num') | join(', ') }})$" % name


ASK = {
    "en": r"A rule keeps a pixel when $R > 0.8$ and laser-dot redness above $0.5$. Which of these pixels $(R, G, B)$ does it keep? Tick all.",
    "vi": r"Một quy tắc giữ lại điểm ảnh khi $R > 0.8$ và độ đỏ dùng khi dò chấm laser lớn hơn $0.5$. Nó giữ những điểm ảnh $(R, G, B)$ nào dưới đây? Chọn tất cả.",
}
RIGHT = [rgb("right[0]"), rgb("right[1]")]
WRONG = [
    (rgb("wrong[0]"), {"en": rgb("wrong[0]") + " is white or close to it: $R$ is high, but so are $G$ and $B$.", "vi": rgb("wrong[0]") + " trắng hoặc gần như trắng: $R$ cao, nhưng $G$ và $B$ cũng cao."}),
    (rgb("wrong[1]"), {"en": rgb("wrong[1]") + " is red enough, but its $R$ is not above 0.8.", "vi": rgb("wrong[1]") + " đủ đỏ, nhưng $R$ của nó không vượt 0.8."}),
    (rgb("wrong[2]"), {"en": rgb("wrong[2]") + ": one other channel, at {{ near | num }}, is too close to $R$.", "vi": rgb("wrong[2]") + ": có một kênh khác bằng {{ near | num }}, quá gần $R$."}),
]
WHY = {
    "en": "Bright alone would let white in, red alone would let dark red in. A pixel has to pass both, and its $R$ has to be far above the larger of $G$ and $B$.",
    "vi": "Chỉ xét sáng thì màu trắng lọt vào, chỉ xét đỏ thì đỏ sẫm lọt vào. Điểm ảnh phải đạt cả hai, và $R$ phải vượt xa kênh lớn hơn trong $G$ và $B$.",
}
HINTS = [
    {"en": "Check how far red clears the stronger rival.", "vi": "Kênh đỏ hơn kênh mạnh nhất còn lại bao nhiêu?"},
]

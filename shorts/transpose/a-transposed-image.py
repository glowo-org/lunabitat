"""What transposing does to a small image, against the quarter turns."""
from draw import bitmap

KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

SHAPES = [
    ["11111", "10000", "11100", "10000", "10000", "10000"],
    ["11110", "10010", "11110", "10000", "10000", "10000"],
    ["10000", "10000", "10000", "10000", "10000", "11111"],
    ["11110", "00010", "00010", "01110", "00000", "00011"],
    ["10010", "10010", "11111", "00010", "00010", "00010"],
]


def make(rng):
    m = [[int(c) for c in r] for r in SHAPES[int(rng.integers(len(SHAPES)))]]
    if rng.random() < 0.5:
        m = [r[::-1] for r in m]
    if rng.random() < 0.5:
        m = m[::-1]
    over = [list(c) for c in zip(*m)]
    clockwise, counter = [r[::-1] for r in over], over[::-1]
    return {"image": m, "pictures": [over, clockwise, counter, [r[::-1] for r in counter]]}


def check(p):
    import numpy as np

    m = np.array(p["image"])
    want = np.array([[m[i, j] for i in range(m.shape[0])] for j in range(m.shape[1])])
    turned = [want, np.rot90(m, -1), np.rot90(m), np.rot90(want, 2)]
    assert all((np.array(a) == b).all() for a, b in zip(p["pictures"], turned))
    assert len({str(a) for a in p["pictures"]}) == 4


def figures(p, lang):
    return {"image": bitmap(p["image"], cell=18), **{f"r{k}": bitmap(m, cell=16) for k, m in enumerate(p["pictures"])}}


ASK = {
    "en": "![](figure:image)\n\nThis small image is a matrix $M$: a white pixel is 1, a black one is 0. Which picture is $M^\\top$?",
    "vi": "![](figure:image)\n\nẢnh nhỏ này là một ma trận $M$: điểm ảnh trắng là 1, đen là 0. Hình nào là $M^\\top$?",
}
RIGHT = "![](figure:r0)"
WRONG = [
    ("![](figure:r1)", {"en": "This is a quarter turn clockwise: the first row became the last column. It has to become the first.", "vi": "Đây là phép quay một phần tư vòng cùng chiều kim đồng hồ: hàng đầu trở thành cột cuối. Nó phải trở thành cột đầu."}),
    ("![](figure:r2)", {"en": "This is a quarter turn counterclockwise: the first row became the first column, but it runs from the bottom up.", "vi": "Đây là phép quay một phần tư vòng ngược chiều kim đồng hồ: hàng đầu trở thành cột đầu, nhưng lại đi từ dưới lên."}),
    ("![](figure:r3)", {"en": "This is mirrored across the wrong diagonal: the first row became the last column.", "vi": "Hình này lật qua nhầm đường chéo: hàng đầu trở thành cột cuối."}),
]
WHY = {
    "en": "The entry in row $i$, column $j$ goes to row $j$, column $i$. So the first row, read from the left, is now the first column, read from the top. It is a mirror, not a turn.",
    "vi": "Phần tử ở hàng $i$, cột $j$ chuyển tới hàng $j$, cột $i$. Nên hàng đầu, đọc từ trái, giờ là cột đầu, đọc từ trên xuống. Đó là phép lật, không phải phép quay.",
}
HINTS = [
    {"en": "Where does the pixel in row $i$, column $j$ of $M$ go in $M^\\top$?",
     "vi": "Điểm ảnh ở hàng $i$, cột $j$ của $M$ sẽ nằm ở đâu trong $M^\\top$?"},
    {"en": "Follow the top row of $M$ as it becomes a column. On which side does it land, and which end comes first?",
     "vi": "Theo dõi hàng trên cùng của $M$ khi nó thành một cột. Nó nằm ở bên nào, và đầu nào đứng trước?"},
]

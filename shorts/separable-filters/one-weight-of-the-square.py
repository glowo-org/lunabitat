"""One weight of the 2D kernel that two 1D passes amount to."""
KIND = "number"
SECONDS = 20
SEED = "separable-filter/one-weight-of-the-square"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

PLACES = {
    (0, 1): ("in the middle of the top row", "ở giữa hàng trên cùng"), (0, 2): ("in the top right corner", "ở góc trên bên phải"),
    (1, 0): ("in the middle of the left column", "ở giữa cột bên trái"), (1, 2): ("in the middle of the right column", "ở giữa cột bên phải"),
    (2, 0): ("in the bottom left corner", "ở góc dưới bên trái"), (2, 1): ("in the middle of the bottom row", "ở giữa hàng dưới cùng"),
}


def make(rng):
    while True:
        r, c = rng.integers(1, 7, 3).tolist(), rng.integers(1, 7, 3).tolist()
        i, j = list(PLACES)[int(rng.integers(len(PLACES)))]
        answer, swapped, added = c[i] * r[j], c[j] * r[i], c[i] + r[j]
        if len(set(r)) == len(set(c)) == 3 and len({answer, swapped, added}) == 3:
            return {"r": r, "c": c, "place_en": PLACES[(i, j)][0], "place_vi": PLACES[(i, j)][1], "at": [i, j],
                    "down": c[i], "along": r[j], "answer": answer, "swapped": swapped, "added": added}


def check(p):
    import numpy as np

    # where does a single 1 end up? the weight at (i, j) is what it adds to the output pixel opposite
    image = np.zeros((7, 7))
    i, j = p["at"]
    image[3 + i - 1, 3 + j - 1] = 1
    rows = sum(p["r"][b] * np.roll(image, 1 - b, axis=1) for b in range(3))
    both = sum(p["c"][a] * np.roll(rows, 1 - a, axis=0) for a in range(3))
    assert both[3, 3] == p["answer"]


ASK = {
    "en": "Without flipping, a pass along the rows uses the weights $({{ r | join(', ') }})$, left to right. Then a pass along the columns uses $({{ c | join(', ') }})$, top to bottom. A single $3 \\times 3$ kernel does the same. What is its weight {{ place_en }}?",
    "vi": "Không lật kernel, một lượt theo hàng dùng các trọng số $({{ r | join(', ') }})$, từ trái sang phải. Rồi một lượt theo cột dùng $({{ c | join(', ') }})$, từ trên xuống dưới. Một kernel $3 \\times 3$ duy nhất cho cùng kết quả. Trọng số {{ place_vi }} của nó là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("swapped", {"en": "Rows and columns are swapped: the column pass says which row of the kernel, the row pass which column.", "vi": "Hàng và cột bị đổi chỗ: lượt theo cột ứng với hàng của kernel, lượt theo hàng ứng với cột."}),
    ("added", {"en": "The second pass multiplies what the first one gave, so the two weights multiply.", "vi": "Lượt sau nhân lên kết quả của lượt đầu, nên hai trọng số nhân với nhau, không cộng."}),
]
WHY = {
    "en": "The kernel is the column of weights times the row of weights. A pixel there is multiplied by ${{ along }}$ in the row pass and by ${{ down }}$ in the column pass: ${{ along }} \\cdot {{ down }} = {{ answer }}$.",
    "vi": "Kernel đó là cột trọng số nhân với hàng trọng số. Điểm ảnh ở chỗ đó được nhân với ${{ along }}$ trong lượt theo hàng và với ${{ down }}$ trong lượt theo cột: ${{ along }} \\cdot {{ down }} = {{ answer }}$.",
}
HINTS = [
    {"en": "A column of weights times a row of weights.", "vi": "Một cột trọng số nhân một hàng trọng số."},
    {"en": "Which weight of each pass lands {{ place_en }}?", "vi": "Trọng số {{ place_vi }} lấy số nào của mỗi lượt?"},
]

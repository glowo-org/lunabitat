"""The size of D transposed times D, for a long table."""
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 10


def make(rng):
    n, k = int(rng.choice([50, 100, 200, 300, 500, 1000])), int(rng.choice([2, 3, 4, 5]))
    return {"n": n, "k": k, "size": k * k, "other": n * n, "table": n * k}


def check(p):
    import numpy as np

    D = np.ones((p["n"], p["k"]))
    assert (D.T @ D).size == p["size"]


ASK = {
    "en": "The table $D$ has {{ n }} rows, one per pixel, and {{ k }} columns, one per measured quantity. How many entries does the matrix $D^\\top D$ have?",
    "vi": "Bảng $D$ có {{ n }} hàng, mỗi hàng một điểm ảnh, và {{ k }} cột, mỗi cột một đại lượng đo. Ma trận $D^\\top D$ có bao nhiêu phần tử?",
}
ANSWER = "size"
SLIPS = [
    ("other", {"en": "That is $D D^\\top$, which compares every pixel with every pixel.", "vi": "Đó là $D D^\\top$, so mỗi điểm ảnh với mỗi điểm ảnh."}),
    ("table", {"en": "That is how many entries $D$ itself has.", "vi": "Đó là số phần tử của chính $D$."}),
]
WHY = {
    "en": "$D^\\top$ is ${{ k }} \\times {{ n }}$ and $D$ is ${{ n }} \\times {{ k }}$, so the product is ${{ k }} \\times {{ k }}$: every column with every column, however many pixels there are.",
    "vi": "$D^\\top$ có kích thước ${{ k }} \\times {{ n }}$ và $D$ có kích thước ${{ n }} \\times {{ k }}$, nên tích là ${{ k }} \\times {{ k }}$: mỗi cột với mỗi cột, dù có bao nhiêu điểm ảnh.",
}
HINTS = [
    {"en": "Write the size of $D^\\top$ next to the size of $D$. What size is their product?",
     "vi": "Viết kích thước của $D^\\top$ cạnh kích thước của $D$. Tích của chúng có kích thước thế nào?"},
    {"en": "The product has as many rows as $D^\\top$ and as many columns as $D$. The inner number drops out.",
     "vi": "Tích có số hàng bằng số hàng của $D^\\top$ và số cột bằng số cột của $D$. Số ở giữa mất đi."},
]

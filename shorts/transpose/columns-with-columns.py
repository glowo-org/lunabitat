"""An entry of D transposed times D: one column of D with another."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        D = [[int(v) for v in r] for r in rng.integers(-3, 5, (3, 2))]
        i, j = [int(v) for v in rng.integers(0, 2, 2)]
        d = [[r[k] for r in D] for k in (0, 1)]
        dot = lambda a, b: sum(x * y for x, y in zip(a, b))  # noqa: E731
        y, rows, other = dot(d[i], d[j]), dot(D[i], D[j]), dot(d[0], d[1]) if i == j else dot(d[i], d[i])
        if len({y, rows, other}) == 3 and [v for r in D for v in r].count(0) <= 1:
            return {"D": D, "i": i + 1, "j": j + 1, "same": i == j, "a": d[i], "b": d[j], "y": y, "rows": rows, "other": other}


def check(p):
    import numpy as np

    D = np.array(p["D"])
    # one sample after the other: each row adds its products to the table
    assert sum(np.outer(r, r) for r in D)[p["i"] - 1, p["j"] - 1] == p["y"]


ASK = {
    "en": "$D = {{ D | tex }}$. What is the entry of $D^\\top D$ in row {{ i }}, column {{ j }}?",
    "vi": "$D = {{ D | tex }}$. Phần tử của $D^\\top D$ ở hàng {{ i }}, cột {{ j }} bằng bao nhiêu?",
}
ANSWER = "y"
SLIPS = [
    ("rows", {"en": "That comes from the rows of $D$: it is an entry of $D D^\\top$. In $D^\\top D$ the columns meet.", "vi": "Số này tính từ các hàng của $D$: nó là phần tử của $D D^\\top$. Trong $D^\\top D$, các cột gặp nhau."}),
    ("other", {"en": "{% if same %}That is column 1 with column 2. On the diagonal, a column meets itself.{% else %}That is column {{ i }} with itself. This entry takes both columns.{% endif %}", "vi": "{% if same %}Đó là cột 1 với cột 2. Trên đường chéo, một cột gặp chính nó.{% else %}Đó là cột {{ i }} với chính nó. Phần tử này cần cả hai cột.{% endif %}"}),
]
WHY = {
    "en": "Row {{ i }} of $D^\\top$ is column {{ i }} of $D$. {% if same %}It meets column {{ j }}, itself, so the entry is the squared length of that column{% else %}It meets column {{ j }}, so the entry is the dot product of the two columns{% endif %}: ${{ y }}$.",
    "vi": "Hàng {{ i }} của $D^\\top$ là cột {{ i }} của $D$. {% if same %}Nó gặp cột {{ j }}, tức là chính nó, nên phần tử này là bình phương độ dài của cột đó{% else %}Nó gặp cột {{ j }}, nên phần tử này là tích vô hướng của hai cột{% endif %}: ${{ y }}$.",
}
HINTS = [
    {"en": "Which parts of $D$ meet each other in $D^\\top D$: its rows or its columns?",
     "vi": "Trong $D^\\top D$, những phần nào của $D$ gặp nhau: các hàng hay các cột?"},
    {"en": "{% if same %}Use column {{ i }} of $D$ twice: square each of its entries, then add.{% else %}Take columns {{ i }} and {{ j }} of $D$. Multiply them entry by entry, then add.{% endif %}",
     "vi": "{% if same %}Dùng cột {{ i }} của $D$ hai lần: bình phương từng phần tử của nó, rồi cộng lại.{% else %}Lấy cột {{ i }} và cột {{ j }} của $D$. Nhân từng cặp phần tử, rồi cộng lại.{% endif %}"},
]

"""A column of AB is A times that column of B."""
from shorts import mix

KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        u, v = [int(x) for x in rng.choice([-3, -2, -1, 1, 2, 3, 4], 2, replace=False)]
        w = [int(x) for x in rng.choice([-2, -1, 0, 1, 2, 3], 2)]  # the other column of B
        j = int(rng.integers(2))
        B = [[u, w[0]], [v, w[1]]] if j == 0 else [[w[0], u], [w[1], v]]
        row = B[j]
        if w in ([u, v], [0, 0]) or 0 in row or row in ([u, v], [v, u]):
            continue
        say = lambda x, y: mix((x, "a_1"), (y, "a_2"))  # noqa: E731
        return {"B": B, "j": j + 1, "weights": [u, v], "texts": [say(u, v), say(v, u), say(*row)], "multiple": mix((B[j][j], f"a_{j + 1}"))}


def check(p):
    import numpy as np

    A = np.array([[2.0, 7], [11, 3], [5, 13]])
    want = (A @ np.array(p["B"]))[:, p["j"] - 1]
    B, j = p["B"], p["j"] - 1
    u, v = p["weights"]
    tried = [A @ [u, v], A @ [v, u], A @ B[j], B[j][j] * A[:, j]]
    assert [bool(np.allclose(t, want)) for t in tried] == [True, False, False, False]


ASK = {
    "en": "$A$ has the columns $a_1$ and $a_2$, and $B = {{ B | tex }}$. What is column {{ j }} of $AB$?",
    "vi": "$A$ có hai cột $a_1$ và $a_2$, còn $B = {{ B | tex }}$. Cột {{ j }} của $AB$ là gì?",
}
RIGHT = "${{ texts[0] }}$"
WRONG = [
    ("${{ texts[1] }}$", {"en": "The right numbers, but they changed places: the top entry of the column goes with $a_1$.", "vi": "Đúng hai số, nhưng bị đổi chỗ: phần tử trên của cột đi với $a_1$."}),
    ("${{ texts[2] }}$", {"en": "Those numbers are row {{ j }} of $B$. Column {{ j }} of $AB$ uses column {{ j }} of $B$.", "vi": "Đó là các số ở hàng {{ j }} của $B$. Cột {{ j }} của $AB$ dùng cột {{ j }} của $B$."}),
    ("${{ multiple }}$", {"en": "This uses only one entry of $B$. The other entry of column {{ j }} brings in the other column of $A$.", "vi": "Cách này chỉ dùng một phần tử của $B$. Phần tử kia của cột {{ j }} kéo theo cột còn lại của $A$."}),
]
WHY = {
    "en": "Column {{ j }} of $AB$ is $A$ times column {{ j }} of $B$. A matrix times a vector mixes the columns of $A$, here with the weights ${{ weights[0] }}$ and ${{ weights[1] }}$.",
    "vi": "Cột {{ j }} của $AB$ là $A$ nhân với cột {{ j }} của $B$. Ma trận nhân vectơ là tổ hợp các cột của $A$, ở đây với các hệ số ${{ weights[0] }}$ và ${{ weights[1] }}$.",
}
HINTS = [
    {"en": "Column {{ j }} of $AB$ is $A$ times one vector. Which vector?",
     "vi": "Cột {{ j }} của $AB$ là $A$ nhân với một vectơ. Vectơ nào?"},
    {"en": "Take column {{ j }} of $B$. Its entries are the weights: the top one goes with $a_1$, the bottom one with $a_2$.",
     "vi": "Lấy cột {{ j }} của $B$. Các phần tử của nó là hệ số: số trên đi với $a_1$, số dưới đi với $a_2$."},
]

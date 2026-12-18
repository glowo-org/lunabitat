"""One entry of a matrix times a vector."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        A = [[int(v) for v in r] for r in rng.integers(-3, 5, (2, 2))]
        x = [int(v) for v in rng.choice([-2, -1, 2, 3, 4], 2)]
        i = int(rng.integers(2))
        row, col = A[i], [A[0][i], A[1][i]]
        y = sum(a * b for a, b in zip(row, x))
        down = sum(a * b for a, b in zip(col, x))
        other = sum(a * b for a, b in zip(A[1 - i], x))
        if len({y, down, other}) == 3 and 0 not in row and A[0][1] != A[1][0]:
            return {"A": A, "x": x, "i": i + 1, "row": row, "y": y, "down": down, "other": other}


def check(p):
    import numpy as np

    assert (np.array(p["A"]) @ p["x"])[p["i"] - 1] == p["y"]


ASK = {
    "en": r"$A = {{ A | tex }}$, $x = {{ x | tex }}$. What is the {% if i == 1 %}first{% else %}second{% endif %} entry of $Ax$?",
    "vi": r"$A = {{ A | tex }}$, $x = {{ x | tex }}$. Phần tử thứ {% if i == 1 %}nhất{% else %}hai{% endif %} của $Ax$ là bao nhiêu?",
}
ANSWER = "y"
SLIPS = [
    ("down", {"en": "That goes down a column of $A$. An entry of $Ax$ uses a row.", "vi": "Bạn đi dọc theo một cột của $A$. Mỗi phần tử của $Ax$ dùng một hàng."}),
    ("other", {"en": "That is the other entry.", "vi": "Đó là phần tử còn lại."}),
]
WHY = {
    "en": r"Row {{ i }} of $A$ meets $x$: $({{ row[0] }})({{ x[0] }}) + ({{ row[1] }})({{ x[1] }}) = {{ y }}$.",
    "vi": r"Hàng {{ i }} của $A$ gặp $x$: $({{ row[0] }})({{ x[0] }}) + ({{ row[1] }})({{ x[1] }}) = {{ y }}$.",
}
HINTS = [
    {"en": "One entry of $Ax$ uses one row of $A$.", "vi": "Mỗi phần tử của $Ax$ dùng một hàng của $A$."},
    {"en": "Row {{ i }} of $A$: multiply it with $x$ entry by entry, then add.", "vi": "Hàng {{ i }} của $A$: nhân từng phần tử với $x$, rồi cộng lại."},
]

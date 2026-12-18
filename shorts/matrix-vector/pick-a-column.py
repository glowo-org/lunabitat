"""The vector that pulls a multiple of one column out of a matrix."""
KIND = "choice"
SECONDS = 12
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    k, j = int(rng.integers(1, 4)), int(rng.integers(2, 6))
    at = lambda value, place: [value if i == place else 0 for i in range(1, 4)]  # noqa: E731
    swapped = j <= 3 and j != k
    return {"k": k, "j": j, "swapped": swapped, "right": at(j, k),
            "wrong": [at(j, k % 3 + 1), [j, j, j], at(k, j) if swapped else at(1, k)]}


def check(p):
    import numpy as np

    A = np.array([[2, 3, 5], [7, 11, 13], [17, 19, 23]])
    want = p["j"] * A[:, p["k"] - 1]
    assert [(A @ x).tolist() == want.tolist() for x in [p["right"], *p["wrong"]]] == [True, False, False, False]


ASK = {
    "en": "$A$ has three columns. Which $x$ makes $Ax$ equal to {{ j }} times column {{ k }}, whatever $A$ is?",
    "vi": "$A$ có ba cột. Với $x$ nào thì $Ax$ luôn bằng {{ j }} lần cột {{ k }}, dù $A$ là ma trận nào?",
}
RIGHT = "${{ right | tex }}$"
WRONG = [
    ("${{ wrong[0] | tex }}$", {"en": "That picks a different column.", "vi": "Cách đó lấy ra một cột khác."}),
    ("${{ wrong[1] | tex }}$", {"en": "That is {{ j }} times the sum of all three columns.", "vi": "Đó là {{ j }} lần tổng của cả ba cột."}),
    ("${{ wrong[2] | tex }}$",
     {"en": "{% if swapped %}The place of the entry names the column; its size says how many times.{% else %}That gives the column once, not {{ j }} times.{% endif %}",
      "vi": "{% if swapped %}Vị trí của phần tử chỉ ra cột; độ lớn của nó cho biết bao nhiêu lần.{% else %}Cách đó cho cột đó một lần, không phải {{ j }} lần.{% endif %}"}),
]
WHY = {
    "en": "Each entry of $x$ is the weight of one column. Put {{ j }} in place {{ k }} and 0 elsewhere.",
    "vi": "Mỗi phần tử của $x$ là hệ số của một cột. Đặt {{ j }} ở vị trí {{ k }} và 0 ở các vị trí khác.",
}
HINTS = [
    {"en": "$Ax$ is a mix of the columns, and the entries of $x$ are the weights.", "vi": "$Ax$ là tổ hợp của các cột, và các phần tử của $x$ là hệ số."},
    {"en": "You want no part at all of two of the columns.", "vi": "Bạn không muốn lấy chút nào của hai cột còn lại."},
]

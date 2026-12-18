"""A matrix times a vector of ones: the sum of its columns."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        a, b, c, d = [int(v) for v in rng.integers(1, 8, 4)]
        right, down, diagonal, total = [a + b, c + d], [a + c, b + d], [a, d], [a + b + c + d] * 2
        if len({tuple(v) for v in (right, down, diagonal, total)}) == 4:
            return {"A": [[a, b], [c, d]], "right": right, "down": down, "diagonal": diagonal, "total": total}


def check(p):
    import numpy as np

    assert (np.array(p["A"]) @ [1, 1]).tolist() == p["right"]


ASK = {"en": r"What is ${{ A | tex }}{{ [1, 1] | tex }}$?", "vi": r"${{ A | tex }}{{ [1, 1] | tex }}$ bằng bao nhiêu?"}
RIGHT = "${{ right | tex }}$"
WRONG = [
    ("${{ down | tex }}$", {"en": "Those are the totals of the columns. $Ax$ adds along each row.", "vi": "Đó là tổng của từng cột. $Ax$ cộng dọc theo từng hàng."}),
    ("${{ diagonal | tex }}$", {"en": "That is the diagonal of $A$.", "vi": "Đó là đường chéo của $A$."}),
    ("${{ total | tex }}$", {"en": "Each entry uses one row only, not the whole matrix.", "vi": "Mỗi phần tử chỉ dùng một hàng, không dùng cả ma trận."}),
]
WHY = {
    "en": "With ones as weights, $Ax$ is the first column plus the second. So each entry is the sum of one row.",
    "vi": "Với các hệ số bằng 1, $Ax$ là cột thứ nhất cộng cột thứ hai. Nên mỗi phần tử là tổng của một hàng.",
}
HINTS = [
    {"en": "The entries of $x$ are the weights of the columns of $A$. What does it mean that both are 1?", "vi": "Các phần tử của $x$ là hệ số của các cột của $A$. Cả hai bằng 1 thì nghĩa là gì?"},
]

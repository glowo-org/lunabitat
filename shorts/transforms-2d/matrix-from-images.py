"""An entry of a matrix, from where the map sends the two unit arrows."""
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        a, b, c, d = [int(v) for v in rng.integers(-5, 6, 4)]
        if len({a, b, c, d}) == 4 and a * d != b * c:
            top = bool(rng.integers(2))  # the entry off the diagonal, where rows and columns differ
            return {"e1": [a, c], "e2": [b, d], "row": 1 if top else 2, "column": 2 if top else 1, "answer": b if top else c, "flipped": c if top else b}


def check(p):
    import numpy as np

    M = np.array([p["e1"], p["e2"]]).T
    assert (M @ [1, 0]).tolist() == p["e1"] and (M @ [0, 1]).tolist() == p["e2"]
    assert M[p["row"] - 1, p["column"] - 1] == p["answer"]


ASK = {
    "en": "A linear map sends $(1, 0)$ to $({{ e1 | join(', ') }})$ and $(0, 1)$ to $({{ e2 | join(', ') }})$. In its matrix, what is the entry in row {{ row }}, column {{ column }}?",
    "vi": "Một ánh xạ tuyến tính đưa $(1, 0)$ tới $({{ e1 | join(', ') }})$ và $(0, 1)$ tới $({{ e2 | join(', ') }})$. Trong ma trận của nó, phần tử ở hàng {{ row }}, cột {{ column }} là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [("flipped", {"en": "The landing points went in as rows. They are the columns.", "vi": "Các điểm rơi bị viết thành hàng. Chúng là các cột."})]
WHY = {
    "en": "The first column is where $(1, 0)$ lands, the second is where $(0, 1)$ lands: ${{ [[e1[0], e2[0]], [e1[1], e2[1]]] | tex }}$.",
    "vi": "Cột thứ nhất là điểm rơi của $(1, 0)$, cột thứ hai là điểm rơi của $(0, 1)$: ${{ [[e1[0], e2[0]], [e1[1], e2[1]]] | tex }}$.",
}
HINTS = [
    {"en": "Multiply any matrix by $(1, 0)$. Which part of the matrix do you get?", "vi": "Nhân một ma trận bất kỳ với $(1, 0)$. Bạn được phần nào của ma trận?"},
    {"en": "Where $(1, 0)$ lands is the first column, where $(0, 1)$ lands is the second. Write the matrix down and read off the entry.", "vi": "Điểm rơi của $(1, 0)$ là cột thứ nhất, điểm rơi của $(0, 1)$ là cột thứ hai. Hãy viết ma trận ra rồi đọc phần tử đó."},
]

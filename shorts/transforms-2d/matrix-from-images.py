"""A matrix written from where it sends the two unit arrows."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"


def make(rng):
    while True:
        a, b, c, d = [int(v) for v in rng.integers(-3, 4, 4)]
        M = [[a, b], [c, d]]
        options = [M, [[a, c], [b, d]], [[b, a], [d, c]], [[c, d], [a, b]]]
        if a * d != b * c and len({str(o) for o in options}) == 4:
            return {"e1": [a, c], "e2": [b, d], "options": options}


def check(p):
    import numpy as np

    hits = [(np.array(M) @ [1, 0]).tolist() == p["e1"] and (np.array(M) @ [0, 1]).tolist() == p["e2"] for M in p["options"]]
    assert hits == [True, False, False, False]


ASK = {
    "en": "A linear map sends $(1, 0)$ to $({{ e1 | join(', ') }})$ and $(0, 1)$ to $({{ e2 | join(', ') }})$. What is its matrix?",
    "vi": "Một ánh xạ tuyến tính đưa $(1, 0)$ tới $({{ e1 | join(', ') }})$ và $(0, 1)$ tới $({{ e2 | join(', ') }})$. Ma trận của nó là gì?",
}
RIGHT = "${{ options[0] | tex }}$"
WRONG = [
    ("${{ options[1] | tex }}$", {"en": "The landing points went in as rows. They are columns.", "vi": "Các điểm rơi bị viết thành hàng. Chúng là các cột."}),
    ("${{ options[2] | tex }}$", {"en": "The two columns changed places.", "vi": "Hai cột bị đổi chỗ."}),
    ("${{ options[3] | tex }}$", {"en": "The $x$ and $y$ of each landing point changed places.", "vi": "Toạ độ $x$ và $y$ của mỗi điểm rơi bị đổi chỗ."}),
]
WHY = {
    "en": "The first column is where $(1, 0)$ lands, the second is where $(0, 1)$ lands.",
    "vi": "Cột thứ nhất là điểm rơi của $(1, 0)$, cột thứ hai là điểm rơi của $(0, 1)$.",
}

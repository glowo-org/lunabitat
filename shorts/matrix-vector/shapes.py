"""What sizes go in and come out of a matrix times a vector."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
COUNT = 8


def make(rng):
    m, n = [int(v) for v in rng.choice([2, 3, 4, 5, 6], 2, replace=False)]
    return {"m": m, "n": n}


def check(p):
    import numpy as np

    assert (np.ones((p["m"], p["n"])) @ np.ones(p["n"])).shape == (p["m"],)


ASK = {
    "en": r"$A$ has {{ m }} rows and {{ n }} columns. In $y = Ax$, how many entries do $x$ and $y$ have?",
    "vi": r"$A$ có {{ m }} hàng và {{ n }} cột. Trong $y = Ax$, $x$ và $y$ có bao nhiêu phần tử?",
}
RIGHT = {"en": "$x$ has {{ n }}, $y$ has {{ m }}", "vi": "$x$ có {{ n }}, $y$ có {{ m }}"}
WRONG = [
    ({"en": "$x$ has {{ m }}, $y$ has {{ n }}", "vi": "$x$ có {{ m }}, $y$ có {{ n }}"},
     {"en": "The other way round: $x$ needs one entry per column.", "vi": "Ngược lại: $x$ cần một phần tử cho mỗi cột."}),
    ({"en": "both have {{ n }}", "vi": "cả hai đều có {{ n }}"}, {"en": "$y$ is built from columns, and a column has {{ m }} entries.", "vi": "$y$ dựng từ các cột, và mỗi cột có {{ m }} phần tử."}),
    ({"en": "both have {{ m }}", "vi": "cả hai đều có {{ m }}"}, {"en": "$x$ needs one entry per column, and there are {{ n }}.", "vi": "$x$ cần một phần tử cho mỗi cột, và có {{ n }} cột."}),
]
WHY = {
    "en": "$x$ has one weight for each of the {{ n }} columns. $y$ is a mix of columns, so it is as tall as a column: {{ m }}.",
    "vi": "$x$ có một hệ số cho mỗi cột trong {{ n }} cột. $y$ là tổ hợp của các cột, nên nó cao bằng một cột: {{ m }}.",
}
HINTS = [
    {"en": "$Ax$ is a mix of the columns of $A$, and the entries of $x$ are the weights. How many weights do you need?", "vi": "$Ax$ là một tổ hợp của các cột của $A$, và các phần tử của $x$ là hệ số. Cần bao nhiêu hệ số?"},
    {"en": "A mix of columns is as tall as one column. How tall is a column when $A$ has {{ m }} rows?", "vi": "Tổ hợp của các cột thì cao bằng một cột. Một cột cao bao nhiêu khi $A$ có {{ m }} hàng?"},
]

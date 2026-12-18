"""What a nonzero vector sent to zero says about the columns."""
KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
COUNT = 8


def make(rng):
    k, first = int(rng.choice([2, 3, 4, 5])), bool(rng.integers(2))
    return {"k": k, "x": [k, -1] if first else [-1, k], "big": 2 if first else 1, "small": 1 if first else 2}


def check(p):
    import numpy as np

    v = np.array([1, 3])
    columns = {p["small"]: v, p["big"]: p["k"] * v}
    assert not (np.stack([columns[1], columns[2]], 1) @ p["x"]).any()
    columns = {p["big"]: v, p["small"]: p["k"] * v}
    assert (np.stack([columns[1], columns[2]], 1) @ p["x"]).any()


ASK = {
    "en": r"$A{{ x | tex }} = {{ [0, 0] | tex }}$, and no column of $A$ is zero. What does that say about the columns $a_1$ and $a_2$?",
    "vi": r"$A{{ x | tex }} = {{ [0, 0] | tex }}$, và không cột nào của $A$ bằng không. Điều đó nói gì về hai cột $a_1$ và $a_2$?",
}
RIGHT = "$a_{{ big }} = {{ k }}\\,a_{{ small }}$"
WRONG = [
    ("$a_{{ small }} = {{ k }}\\,a_{{ big }}$", {"en": "Write the combination out and move one term across: it is the other one that is longer.", "vi": "Viết tổ hợp ra rồi chuyển vế một số hạng: cột kia mới là cột dài hơn."}),
    ({"en": "they are perpendicular", "vi": "chúng vuông góc"}, {"en": "Perpendicular arrows never cancel each other.", "vi": "Hai mũi tên vuông góc không bao giờ triệt tiêu nhau."}),
    ({"en": "nothing: some $x$ always gives zero", "vi": "không gì cả: lúc nào cũng có $x$ cho kết quả $0$"}, {"en": "Only $x = 0$ always does. A nonzero $x$ that does is special.", "vi": "Chỉ $x = 0$ mới luôn cho kết quả $0$. Có $x$ khác $0$ làm được thì đó là điều đặc biệt."}),
]
WHY = {
    "en": r"$Ax$ is $({{ x[0] }})\,a_1 + ({{ x[1] }})\,a_2 = 0$. Move the term with $-1$ across and you get $a_{{ big }} = {{ k }}\,a_{{ small }}$: the columns are parallel.",
    "vi": r"$Ax$ là $({{ x[0] }})\,a_1 + ({{ x[1] }})\,a_2 = 0$. Chuyển vế số hạng có $-1$, bạn được $a_{{ big }} = {{ k }}\,a_{{ small }}$: hai cột song song.",
}
HINTS = [
    {"en": "Write $Ax$ as a combination of the columns $a_1$ and $a_2$. Which weights do they get?", "vi": "Hãy viết $Ax$ thành tổ hợp của hai cột $a_1$ và $a_2$. Mỗi cột có hệ số bao nhiêu?"},
    {"en": "You get $({{ x[0] }})\\,a_1 + ({{ x[1] }})\\,a_2 = 0$. Move the term with $-1$ to the other side.", "vi": "Bạn được $({{ x[0] }})\\,a_1 + ({{ x[1] }})\\,a_2 = 0$. Hãy chuyển số hạng có $-1$ sang vế kia."},
]

"""The translation of two rigid motions in a row."""
KIND = "choice"
SECONDS = 30
ALSO = ["homogeneous-coordinates"]
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TURNS = {"left": [[0, -1], [1, 0]], "right": [[0, 1], [-1, 0]], "half": [[-1, 0], [0, -1]]}


def make(rng):
    turn = lambda R, t: [sum(a * b for a, b in zip(r, t)) for r in R]  # noqa: E731
    while True:
        first, second = [TURNS[str(k)] for k in rng.choice(list(TURNS), 2)]
        t1, t2 = [[int(v) for v in rng.choice([-3, -2, -1, 1, 2, 3, 4, 5], 2)] for _ in range(2)]
        add = lambda a, b: [x + y for x, y in zip(a, b)]  # noqa: E731
        options = [add(turn(second, t1), t2), add(t1, t2), add(turn(first, t2), t1), turn(second, add(t1, t2))]
        if first != second and len({tuple(o) for o in options}) == 4:
            block = lambda R, t: [[*R[0], t[0]], [*R[1], t[1]], [0, 0, 1]]  # noqa: E731
            return {"first": block(first, t1), "second": block(second, t2), "t1": t1, "t2": t2, "turned": turn(second, t1), "options": options}


def check(p):
    import numpy as np

    # where the origin ends: the rotations leave it alone, so only the translation shows
    x = np.array(p["second"]) @ (np.array(p["first"]) @ [0, 0, 1])
    assert [o == x[:2].tolist() for o in p["options"]] == [True, False, False, False]


ASK = {
    "en": "A point $(x, y, 1)$ is moved first by $A = {{ first | tex }}$, then by $B = {{ second | tex }}$. One matrix does both. What are the top two entries of its last column?",
    "vi": "Một điểm $(x, y, 1)$ được dời bằng $A = {{ first | tex }}$ trước, rồi bằng $B = {{ second | tex }}$. Một ma trận làm cả hai việc. Hai phần tử trên cùng ở cột cuối của nó là gì?",
}
RIGHT = "$({{ options[0] | join(', ') }})$"
WRONG = [
    ("$({{ options[1] | join(', ') }})$", {"en": "The two shifts were just added. The shift of $A$ is already in the point when $B$ turns it.", "vi": "Hai phần tịnh tiến chỉ được cộng lại. Khi $B$ quay điểm, phần tịnh tiến của $A$ đã nằm trong điểm đó rồi."}),
    ("$({{ options[2] | join(', ') }})$", {"en": "That is the last column of $AB$: first $B$, then $A$.", "vi": "Đó là cột cuối của $AB$: $B$ trước, rồi $A$."}),
    ("$({{ options[3] | join(', ') }})$", {"en": "The rotation of $B$ turned both shifts. $B$ turns first and shifts afterwards, so its own shift is not turned.", "vi": "Ở đây phép quay của $B$ đã quay cả hai phần tịnh tiến. $B$ quay trước rồi mới dịch, nên phần tịnh tiến của chính nó không bị quay."}),
]
WHY = {
    "en": "The matrix is $BA$. The rotation of $B$ turns the shift of $A$ into $({{ turned | join(', ') }})$, then $B$ adds its own shift $({{ t2 | join(', ') }})$.",
    "vi": "Ma trận đó là $BA$. Phép quay của $B$ biến phần tịnh tiến của $A$ thành $({{ turned | join(', ') }})$, rồi $B$ cộng thêm phần tịnh tiến của nó, $({{ t2 | join(', ') }})$.",
}
HINTS = [
    {"en": "The last column shows where the point $(0, 0, 1)$ ends up. Can you just follow that point?",
     "vi": "Cột cuối cho biết điểm $(0, 0, 1)$ rơi vào đâu. Có thể chỉ theo dõi riêng điểm đó không?"},
    {"en": "Apply $A$ to $(0, 0, 1)$ first, then apply $B$ to the result. No need to multiply the two matrices.",
     "vi": "Cho $A$ tác động lên $(0, 0, 1)$ trước, rồi cho $B$ tác động lên kết quả. Không cần nhân hai ma trận."},
]

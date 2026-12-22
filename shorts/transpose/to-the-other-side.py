"""A matrix moves to the other side of a dot product by being transposed."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        A = [[int(v) for v in r] for r in rng.integers(-3, 4, (2, 2))]
        x, y = [[int(v) for v in rng.choice([-3, -2, -1, 1, 2, 3, 4], 2)] for _ in range(2)]
        Ax = [A[0][0] * x[0] + A[0][1] * x[1], A[1][0] * x[0] + A[1][1] * x[1]]
        Atx = [A[0][0] * x[0] + A[1][0] * x[1], A[0][1] * x[0] + A[1][1] * x[1]]
        s, stuck = [v[0] * y[0] + v[1] * y[1] for v in (Atx, Ax)]
        if s != stuck and 0 not in Ax + Atx and max(map(abs, Ax + Atx)) <= 9:
            return {"A": A, "x": x, "y": y, "Ax": Ax, "Atx": Atx, "s": s, "stuck": stuck}


def check(p):
    import numpy as np

    A, x, y = np.array(p["A"]), np.array(p["x"]), np.array(p["y"])
    assert x @ (A @ y) == p["s"] and (A @ x).tolist() == p["Ax"] and (A.T @ x).tolist() == p["Atx"]


ASK = {
    "en": "You do not know $A$ or $x$, only $Ax = {{ Ax | tex }}$ and $A^\\top x = {{ Atx | tex }}$. For $y = {{ y | tex }}$, what is the dot product $x \\cdot (Ay)$?",
    "vi": "Bạn không biết $A$ và $x$, chỉ biết $Ax = {{ Ax | tex }}$ và $A^\\top x = {{ Atx | tex }}$. Với $y = {{ y | tex }}$, tích vô hướng $x \\cdot (Ay)$ bằng bao nhiêu?",
}
ANSWER = "s"
SLIPS = [("stuck", {"en": "That is $(Ax) \\cdot y$. When $A$ moves from $y$ to $x$, it has to be transposed.", "vi": "Đó là $(Ax) \\cdot y$. Khi chuyển từ $y$ sang $x$, $A$ phải được chuyển vị."})]
WHY = {
    "en": "$x \\cdot (Ay) = x^\\top A\\,y = (A^\\top x) \\cdot y$. So it is $({{ Atx[0] }})({{ y[0] }}) + ({{ Atx[1] }})({{ y[1] }}) = {{ s }}$.",
    "vi": "$x \\cdot (Ay) = x^\\top A\\,y = (A^\\top x) \\cdot y$. Vậy nó bằng $({{ Atx[0] }})({{ y[0] }}) + ({{ Atx[1] }})({{ y[1] }}) = {{ s }}$.",
}
HINTS = [
    {"en": "Can you move $A$ away from $y$ and over to $x$, so that you use a vector you know?",
     "vi": "Có chuyển được $A$ từ phía $y$ sang phía $x$ để dùng một vectơ đã biết không?"},
    {"en": "Write it as $(x^\\top A)\\,y$. Transpose the row $x^\\top A$: which of the two known vectors do you get?",
     "vi": "Viết nó thành $(x^\\top A)\\,y$. Chuyển vị hàng $x^\\top A$: bạn được vectơ nào trong hai vectơ đã biết?"},
]

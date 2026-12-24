"""elimination: clear one column after the other below its pivot, then solve from the last equation up."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Elimination", "vi": "Phép khử (elimination)"}
ALSO = ["Gaussian elimination", "row reduction", "row operations", "back substitution", "pivot",
        "system of linear equations", "np.linalg.solve"]

TEXT = {
    "en": r"""**Elimination** solves a system of linear equations: take a multiple of one row away from another, so that an unknown disappears, until the last equation holds only one. The right-hand side goes along; the solution stays the same.

![Each row is an equation: the first is $2x + y + z = 3$. Blue: the pivot. Orange: the entries to clear.](figure:example)

1. **Clear the first column** below its top entry, the **pivot**: from each row below, subtract (entry / pivot) times the first row.
2. **Do the same** with the second row and column, and so on, until only zeros are left below the diagonal (**upper triangular**).
3. **Back substitution**: solve the last equation, put its value into the one above, and so on up.

**A pivot of 0** clears nothing. First swap its row with one below whose entry there is not 0.

**The trap.** Read both numbers from the matrix as it is now: $3/1$ in the second step, not $4/3$.

For $n$ unknowns this costs about $n^3/3$ multiplications.""",
    "vi": r"""**Phép khử (elimination)** giải một hệ phương trình tuyến tính: lấy một hàng trừ đi một bội của hàng khác để một ẩn biến mất, cứ thế cho đến khi phương trình cuối chỉ còn một ẩn. Vế phải cũng được trừ theo, nên nghiệm không đổi.

![Mỗi hàng là một phương trình: hàng đầu là $2x + y + z = 3$. Xanh dương: phần tử trụ. Cam: các phần tử cần khử.](figure:example)

1. **Khử cột đầu.** Phần tử trên cùng của cột là **phần tử trụ (pivot)**. Lấy mỗi hàng bên dưới trừ đi hàng đầu nhân với (phần tử cần khử / phần tử trụ).
2. **Làm như vậy** với hàng thứ hai và cột thứ hai, rồi tiếp tục, cho đến khi bên dưới đường chéo chỉ còn số 0: ma trận lúc đó là **tam giác trên (upper triangular)**.
3. **Thế ngược (back substitution)**: giải phương trình cuối, thay giá trị tìm được vào phương trình ngay trên, và cứ thế đi lên.

**Phần tử trụ bằng 0** thì không khử được gì. Trước hết hãy đổi chỗ hàng của nó với một hàng bên dưới có phần tử khác 0 ở cột đó.

**Chỗ dễ sai.** Đọc cả hai số từ ma trận ở thời điểm hiện tại: ở bước thứ hai là $3/1$, không phải $4/3$.

Với $n$ ẩn, phép khử tốn khoảng $n^3/3$ phép nhân.""",
}

WORDS = {"en": {"row": "row", "up": "from the bottom up:"}, "vi": {"row": "hàng", "up": "từ dưới lên:"}}


def figures(p, lang):
    """The example in three states, one below the other, with what happens to each row beside it."""
    row = WORDS[lang]["row"]
    start = [[2, 1, 1, 3], [4, 3, 4, 9], [2, 4, 9, 16]]
    states = [start]
    for k in range(2):
        M = [r[:] for r in states[-1]]
        for i in range(k + 1, 3):
            m = M[i][k] // M[k][k]
            M[i] = [u - m * v for u, v in zip(M[i], M[k])]
        states.append(M)
    w, h, left, top, gap = 32, 27, 18, 32, 32
    f = canvas(344, top + 3 * 3 * h + 2 * gap + 10)
    beside = left + 4 * w + 20
    for k, M in enumerate(states):
        y = top + k * (3 * h + gap)
        clear = [(i, k) for i in range(k + 1, 3)]
        fills = {(k, k): "blue", **{q: "orange" for q in clear}} if k < 2 else {}
        zeros = [(i, j) for i in range(3) for j in range(3) if i > j and j < k]
        f.matrix(M, at=(left, y), cell=(w, h), fills=fills, strong=[(k, k)] if k < 2 else [], dim=zeros, bar=3,
                 heads=["x", "y", "z"] if k == 0 else None)
        for i, j in clear:
            m = M[i][j] // M[k][k]
            f.note((beside, y + (i + 0.5) * h), rf"{row} ${i + 1} - {m} \cdot$ {row} ${k + 1}$", "ink", anchor="start")
        if k < 2:
            f.arrow((left + 2 * w, y + 3 * h + 7), (left + 2 * w, y + 3 * h + gap - 7), "gray", width=1.8)
    f.note((beside, y - 14), WORDS[lang]["up"], anchor="start")
    for i, text in enumerate((r"x = (3 + 1 - 2) / 2 = 1", r"y = 3 - 2 \cdot 2 = -1", r"z = 4 / 2 = 2")):
        f.label((beside, y + (i + 0.5) * h), text, "green", anchor="start")
    return {"example": f}

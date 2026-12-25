"""matrix-inverse: the matrix that leads back, its formula for 2x2, of a product, and when there is none."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Inverse of a matrix", "vi": "Ma trận nghịch đảo (inverse matrix)"}
ALSO = ["inverse matrix", "invertible", "singular matrix", "np.linalg.inv"]

TEXT = {
    "en": r"""The **inverse** $A^{-1}$ of a square matrix $A$ is the matrix that leads back: $A^{-1}(Ax) = x$ for every $x$. So $A^{-1}A = I$, the identity matrix, and $A A^{-1} = I$ too.

For two rows and two columns: swap $a$ and $d$, change the signs of $b$ and $c$, divide by $ad - bc$.

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

$$
\begin{bmatrix} 3 & 1 \\ 4 & 2 \end{bmatrix}^{-1} = \frac12 \begin{bmatrix} 2 & -1 \\ -4 & 3 \end{bmatrix}
$$

**When there is none.** $ad - bc$ is the **determinant**: the number by which $A$ multiplies areas (negative if it mirrors). If it is 0, $A$ presses the plane flat: many points land on one place, and no matrix leads each one back. $A$ is **singular**.

**A product** is undone last step first: $(AB)^{-1} = B^{-1}A^{-1}$.

![There (above): first $B$, then $A$. Back (below): first $A^{-1}$, then $B^{-1}$.](figure:there_and_back)

**Larger matrices**: column $j$ of $A^{-1}$ solves $Ax = e_j$, column $j$ of $I$, by [elimination](concept:gaussian-elimination). They can be singular too. To solve one system $Ax = b$, eliminate directly.

**The trap.** In numpy, `1 / A` divides entry by entry. The inverse is `np.linalg.inv(A)`.""",
    "vi": r"""**Ma trận nghịch đảo (inverse matrix)** $A^{-1}$ của một ma trận vuông $A$ là ma trận dẫn ngược về: $A^{-1}(Ax) = x$ với mọi $x$. Vì vậy $A^{-1}A = I$, ma trận đơn vị (identity matrix), và $A A^{-1} = I$ cũng đúng.

Với ma trận hai hàng hai cột: đổi chỗ $a$ và $d$, đổi dấu $b$ và $c$, rồi chia cho $ad - bc$.

$$
\begin{bmatrix} a & b \\ c & d \end{bmatrix}^{-1} = \frac{1}{ad - bc} \begin{bmatrix} d & -b \\ -c & a \end{bmatrix}
$$

$$
\begin{bmatrix} 3 & 1 \\ 4 & 2 \end{bmatrix}^{-1} = \frac12 \begin{bmatrix} 2 & -1 \\ -4 & 3 \end{bmatrix}
$$

**Khi nào không có nghịch đảo.** $ad - bc$ là **định thức (determinant)**: con số mà $A$ nhân vào mọi diện tích (âm nếu $A$ lật hình). Nếu nó bằng 0, $A$ ép bẹp mặt phẳng: nhiều điểm rơi vào cùng một chỗ, và không ma trận nào đưa được từng điểm về chỗ cũ. Khi đó $A$ **suy biến (singular)**.

**Một tích** được hoàn tác từ bước cuối trở về: $(AB)^{-1} = B^{-1}A^{-1}$.

![Lượt đi (trên): $B$ trước, rồi $A$. Lượt về (dưới): $A^{-1}$ trước, rồi $B^{-1}$.](figure:there_and_back)

**Ma trận lớn hơn**: cột $j$ của $A^{-1}$ là nghiệm của $Ax = e_j$, với $e_j$ là cột $j$ của $I$, giải bằng [phép khử](concept:gaussian-elimination). Ma trận lớn cũng có thể suy biến. Nếu chỉ cần giải một hệ $Ax = b$ thì khử thẳng trên hệ đó.

**Chỗ dễ sai.** Trong numpy, `1 / A` chia từng phần tử một. Ma trận nghịch đảo là `np.linalg.inv(A)`.""",
}

F = [(0, 0), (0.4, 0), (0.4, 0.8), (1, 0.8), (1, 1.2), (0.4, 1.2), (0.4, 1.6), (1.3, 1.6), (1.3, 2), (0, 2)]
MAPS = {"B": [[2, 0], [0, 1]], "A": [[0, -1], [1, 0]]}  # twice as wide; a quarter turn, y up


def figures(p, lang):
    """The F, after B, after A, with an arrow there and an arrow back between neighbours."""
    unit, y = 22, 78  # pixels to a unit; where the feet of the shapes are
    f = canvas(344, 110)
    shape, name = F, "x"
    for (left, right), step, color in zip(((6, 48), (104, 176), (232, 338)), ("", "B", "A"), ("gray", "blue", "green")):
        if step:
            M = MAPS[step]
            shape = [(M[0][0] * a + M[0][1] * b, M[1][0] * a + M[1][1] * b) for a, b in shape]
            name = step + name
            f.arrow((left - 48, y - 40), (left - 8, y - 40), "ink", width=1.8)
            f.label((left - 28, y - 54), step)
            f.arrow((left - 8, y - 12), (left - 48, y - 12), "purple", width=1.8)
            f.label((left - 28, y + 4), step + "^{-1}", "purple")
        xs = [a for a, _ in shape]
        origin = (left + right) / 2 - unit * (min(xs) + max(xs)) / 2
        f.polygon([(origin + unit * a, y - unit * b) for a, b in shape], color, opacity=0.25)
        f.label(((left + right) / 2, y + 18), name)
    return {"there_and_back": f}

"""transpose, in short: what See why opens."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Transpose", "vi": "Chuyển vị"}
ALSO = ["matrix transpose", "transposed matrix", "np.transpose"]

TEXT = {
    "en": r"""The transpose $A^\top$ is $A$ with its rows written as columns. The first row becomes the first column:

$$\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^\top = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}$$

- **A [product](concept:matrix-multiplication)**: transpose each factor, reverse the order, $(AB)^\top = B^\top A^\top$. Two transposes cancel: $(A^\top)^\top = A$.
- **A table of points** moved by $M$: one point per column, `M @ P`; one per row, `P @ M.T`. `P @ M` may run, but is another map.
- **A dot product**: $x \cdot (Ay) = (A^\top x) \cdot y$.
- $D^\top D$ holds the dot products of $D$'s columns. It is **symmetric**: equal to its own transpose.""",
    "vi": r"""Chuyển vị $A^\top$ là $A$ với các hàng được viết thành cột. Hàng đầu trở thành cột đầu:

$$\begin{bmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \end{bmatrix}^\top = \begin{bmatrix} 1 & 4 \\ 2 & 5 \\ 3 & 6 \end{bmatrix}$$

- **Một [tích](concept:matrix-multiplication)**: chuyển vị từng thừa số và đảo ngược thứ tự, $(AB)^\top = B^\top A^\top$. Chuyển vị hai lần thì như cũ: $(A^\top)^\top = A$.
- **Một bảng điểm** đi qua $M$: mỗi cột một điểm thì `M @ P`; mỗi hàng một điểm thì `P @ M.T`. `P @ M` có khi cũng chạy được, nhưng là một ánh xạ khác.
- **Một tích vô hướng**: $x \cdot (Ay) = (A^\top x) \cdot y$.
- $D^\top D$ chứa tích vô hướng của các cột của $D$ với nhau. Nó **đối xứng**: bằng chuyển vị của chính nó.""",
}

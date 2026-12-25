"""structure-tensor: the gradients of a window gathered in one 2x2 matrix, as sums of products and as a table times itself."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Structure tensor", "vi": "Tensor cấu trúc (structure tensor)"}
ALSO = ["second moment matrix", "autocorrelation matrix", "auto-correlation matrix", "Harris matrix"]

TEXT = {
    "en": r"""The **structure tensor** of a window is a $2 \times 2$ matrix that gathers the gradients of all its pixels.

The [gradient](concept:image-gradients) of a pixel is $(I_x, I_y)$: how fast the brightness grows to the right and downwards. (With $y$ up, $I_y$ and $\sum I_x I_y$ change sign.) Take the products at each pixel, then sum each over the window:

$$
M = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix}
$$

![The gradients of four pixels; the same in the table $G$, one per row, top left first; the sums in $M$.](figure:gather)

For example, $\sum I_x I_y = 2 \cdot 0 + 1 \cdot (-1) + 2 \cdot 1 + 0 \cdot 1 = 1$.

With one gradient per row in the table $G$, this is one product with its [transpose](concept:matrix-transpose):

$$
M = G^\top G
$$

So $M$ is **symmetric**, and its entries are the [dot products](concept:dot-product) of the columns of $G$. In a video, the change in time $I_t$ adds a third column, and $M$ is $3 \times 3$.

An image has one such matrix per pixel, for the window around it. Some methods give the pixels near the centre more weight.

**The trap.** Sum the products, do not multiply the sums: $\sum I_x \cdot \sum I_y = 5 \cdot 1 = 5$, not 1.""",
    "vi": r"""**Tensor cấu trúc (structure tensor)** của một cửa sổ là một ma trận $2 \times 2$ gom gradient của mọi điểm ảnh trong cửa sổ đó.

[Gradient](concept:image-gradients) của một điểm ảnh là $(I_x, I_y)$: độ sáng tăng nhanh bao nhiêu khi đi sang phải và khi đi xuống. (Nếu $y$ hướng lên, $I_y$ và $\sum I_x I_y$ đổi dấu.) Tính các tích tại từng điểm ảnh, rồi cộng mỗi tích trên cả cửa sổ:

$$
M = \begin{bmatrix} \sum I_x^2 & \sum I_x I_y \\ \sum I_x I_y & \sum I_y^2 \end{bmatrix}
$$

![Gradient của bốn điểm ảnh; cũng các gradient đó trong bảng $G$, mỗi hàng một gradient, bắt đầu từ điểm trên cùng bên trái; các tổng trong $M$.](figure:gather)

Chẳng hạn, $\sum I_x I_y = 2 \cdot 0 + 1 \cdot (-1) + 2 \cdot 1 + 0 \cdot 1 = 1$.

Khi mỗi hàng của bảng $G$ là một gradient, tất cả chỉ là một phép nhân $G$ với [chuyển vị (transpose)](concept:matrix-transpose) của nó:

$$
M = G^\top G
$$

Vì vậy $M$ **đối xứng (symmetric)**, và các phần tử của nó là [tích vô hướng](concept:dot-product) của các cột của $G$ với nhau. Với video, độ thay đổi theo thời gian $I_t$ là cột thứ ba của $G$, và $M$ là ma trận $3 \times 3$.

Một ảnh có mỗi điểm ảnh một ma trận như vậy, tính trên cửa sổ quanh điểm đó. Một số phương pháp gán trọng số lớn hơn cho các điểm ảnh gần tâm.

**Chỗ dễ sai.** Hãy cộng các tích, đừng nhân các tổng: $\sum I_x \cdot \sum I_y = 5 \cdot 1 = 5$, không phải 1.""",
}

GRADIENTS = [(2, 0), (1, -1), (2, 1), (0, 1)]  # of the four pixels, row by row, y down


def figures(p, lang):
    """The window with an arrow per pixel, its gradients as the rows of G, and the sums in M."""
    f = canvas(352, 188)
    side, x0, y0 = 54, 4, 40
    for i, (gx, gy) in enumerate(GRADIENTS):
        x, y = x0 + side * (i % 2), y0 + side * (i // 2)
        f.polygon([(x, y), (x + side, y), (x + side, y + side), (x, y + side)], "gray", opacity=0.06, width=1)
        cx, cy, step = x + side / 2, y + side / 2, 17
        f.arrow((cx - gx * step / 2, cy - gy * step / 2), (cx + gx * step / 2, cy + gy * step / 2), "ink", width=2.2)
    middle = y0 + side
    f.arrow((120, middle), (142, middle), "gray", width=1.6)
    cell = 34
    f.matrix([list(g) for g in GRADIENTS], at=(158, middle - 2 * cell), cell=cell, cols={0: "blue", 1: "orange"},
             heads=[("I_x", "blue"), ("I_y", "orange")])
    f.arrow((238, middle), (260, middle), "gray", width=1.6)
    xx, xy, yy = (sum(g[i] * g[j] for g in GRADIENTS) for i, j in ((0, 0), (0, 1), (1, 1)))
    f.matrix([[xx, xy], [xy, yy]], at=(276, middle - cell), cell=cell,
             fills={(0, 0): "blue", (0, 1): "purple", (1, 0): "purple", (1, 1): "orange"})
    f.label((158 + cell, middle + 2 * cell + 16), "G")
    f.label((276 + cell, middle + cell + 16), "M")
    return {"gather": f}

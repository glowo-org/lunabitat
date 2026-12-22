"""transforms-2d, in short: what See why opens."""
from draw import Widget

TITLE = {"en": "2D transforms", "vi": "Phép biến đổi 2D"}
ALSO = ["rotation", "reflection", "shear", "scaling"]

TEXT = {
    "en": r"""The columns of the matrix say where $(1, 0)$ and $(0, 1)$ land. Everything else follows from that.

- **Rotation**: $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$. With $y$ up it turns counterclockwise, on a screen ($y$ down) clockwise. To undo it, take the transpose.
- **Reflection**: keeps lengths too, but mirrors.
- **Shear**: one unit arrow stays, the other slides.
- **Scaling**: numbers only on the diagonal.

About a centre $c$: subtract $c$, apply the matrix, add $c$.

![](figure:try)""",
    "vi": r"""Các cột của ma trận cho biết $(1, 0)$ và $(0, 1)$ rơi vào đâu. Mọi thứ khác suy ra từ đó.

- **Phép quay**: $\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}$. Khi $y$ hướng lên, nó quay ngược chiều kim đồng hồ; trên màn hình ($y$ hướng xuống) thì cùng chiều. Muốn quay lại, lấy ma trận chuyển vị.
- **Phép đối xứng**: cũng giữ độ dài, nhưng lật hình như soi gương.
- **Phép trượt**: một vectơ đơn vị đứng yên, vectơ kia trượt.
- **Phép co giãn**: chỉ có số trên đường chéo.

Quanh tâm $c$: trừ $c$, nhân ma trận, cộng $c$.

![](figure:try)""",
}

LABELS = {
    "en": {"hint": "Drag a₁ and a₂, the two columns: they are where (1, 0) and (0, 1) land. The F goes along.", "reset": "Reset",
           "plane": "A linear map of the plane", "matrix": "The matrix"},
    "vi": {"hint": "Kéo a₁ và a₂, hai cột của ma trận: đó là nơi (1, 0) và (0, 1) rơi vào. Chữ F đi theo.", "reset": "Làm lại",
           "plane": "Một ánh xạ tuyến tính của mặt phẳng", "matrix": "Ma trận"},
}


def figures(p, lang):
    return {"try": Widget("linear-map", {"matrix": [[0, -1], [1, 0]], "range": 4, "snap": 0.5, "shape": [(0, 0), (0.5, 0), (0.5, 1), (1.2, 1), (1.2, 1.5), (0.5, 1.5), (0.5, 2), (1.6, 2), (1.6, 2.5), (0, 2.5)], "names": ["a_1", "a_2"], "readout": ["matrix"], "flip": False, "labels": LABELS[lang]})}

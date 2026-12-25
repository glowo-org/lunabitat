"""image-moments, in short: what See why opens, with a mask whose centroid and long axis one can move."""
from draw import Widget, bitmap

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Image moments", "vi": "Momen của hình"}
ALSO = ["central moments", "centroid", "center of mass", "centre of mass", "major axis", "blob orientation"]

TEXT = {
    "en": r"""**Image moments** say where a white shape lies and which way it points. $x$ is the column, $y$ the row, counted down.

- **Centroid** $(c_x, c_y)$: the mean $x$ and $y$. One far pixel pulls it.
- **Central moments** measure from the centroid, so they stay when the shape moves. $\mu_{20} = {\sum (x - c_x)^2}$ is the spread across, $\mu_{02} = {\sum (y - c_y)^2}$ the spread down. $\mu_{11} = {\sum (x - c_x)(y - c_y)}$ is positive when it goes down to the right.
- **Angle of the long axis**, positive downwards:

$$\theta = \tfrac{1}{2} \operatorname{arctan2}(2\mu_{11},\ \mu_{20} - \mu_{02})$$

**Traps.** `np.nonzero` gives rows first. Plain `arctan` fails beyond $45^\circ$.

![](figure:try)""",
    "vi": r"""**Momen của hình** cho biết một hình trắng nằm ở đâu và hướng về phía nào. $x$ là cột, $y$ là hàng, đếm từ trên xuống.

- **Trọng tâm (centroid)** $(c_x, c_y)$: trung bình của $x$ và trung bình của $y$. Chỉ một điểm ở xa cũng kéo nó đi.
- **Momen trung tâm (central moment)** đo từ trọng tâm, nên dời hình đi thì chúng không đổi. $\mu_{20} = {\sum (x - c_x)^2}$ là độ trải ngang, $\mu_{02} = {\sum (y - c_y)^2}$ là độ trải dọc. $\mu_{11} = {\sum (x - c_x)(y - c_y)}$ dương khi hình đi xuống về bên phải.
- **Góc của trục dài**, dương khi quay xuống dưới:

$$\theta = \tfrac{1}{2} \operatorname{arctan2}(2\mu_{11},\ \mu_{20} - \mu_{02})$$

**Chỗ dễ sai.** `np.nonzero` trả về hàng trước. Dùng `arctan` thường thì sai khi trục dốc hơn $45^\circ$.

![](figure:try)""",
}

# A bar that goes down to the right, with room on the right for a far pixel.
MASK = [
    "...........",
    "...........",
    ".##........",
    ".####......",
    "...####....",
    ".....##....",
    "...........",
    "...........",
]
LABELS = {
    "en": {"centroid": "centroid", "none": "no long axis", "reset": "Reset", "hint": "Blue: the long axis. Press a pixel to switch it on or off: add one far away, or make the shape lean the other way."},
    "vi": {"centroid": "trọng tâm", "none": "không có trục dài", "reset": "Làm lại", "hint": "Đường xanh dương: trục dài. Bấm vào một điểm ảnh để bật hoặc tắt nó: thử thêm một điểm ở xa, hoặc cho hình nghiêng về phía kia."},
}


def figures(p, lang):
    return {"try": Widget("moments", {"mask": MASK, "labels": LABELS[lang]}, bitmap([[int(c == "#") for c in r] for r in MASK]))}

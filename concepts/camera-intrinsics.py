"""camera-intrinsics: focal length and centre in pixels, normalised coordinates, and K that writes them down."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Camera intrinsics", "vi": "Nội tham số của máy ảnh (intrinsics)"}
ALSO = ["intrinsic matrix", "intrinsic parameters", "camera matrix", "calibration matrix", "focal length",
        "principal point", "normalized image coordinates", "normalised image coordinates"]

TEXT = {
    "en": r"""The **intrinsics** of a pinhole camera say which pixel each direction lands on: two **focal lengths** $f_x, f_y$ and the **principal point** $(c_x, c_y)$, the pixel straight ahead.

In [the camera's own frame](concept:rigid-transform), $x$ points right, $y$ down and $z$ forward. A point $(X, Y, Z)$ has the **normalised coordinates** $x = X/Z$ and $y = Y/Z$: where its ray crosses the plane at depth 1. Then

$$
u = f_x \, x + c_x \qquad v = f_y \, y + c_y
$$

$$
x = \frac{u - c_x}{f_x} \qquad y = \frac{v - c_y}{f_y}
$$

![Seen from above, with $f_x = 100$ and $c_x = 50$: the ray crosses depth 1 at $x = 0.3$, which is $u = 100 \cdot 0.3 + 50 = 80$.](figure:ray)

So $f_x$ is the number of pixels in one unit of $x$. In [homogeneous coordinates](concept:homogeneous-coordinates), one matrix does both:

$$
\begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = K \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} \qquad K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}
$$

The 0 beside $f_x$ is the **skew**. Few cameras have another number there.

**The trap.** A pixel gives back a direction, not a point: every point on the ray lands on it. And these focal lengths are in pixels, not millimetres: at half the image size, they halve.""",
    "vi": r"""**Nội tham số (intrinsics)** của một máy ảnh lỗ kim (pinhole) cho biết mỗi hướng nhìn ứng với điểm ảnh nào. Chúng gồm hai **tiêu cự (focal length)** $f_x, f_y$ và **điểm chính (principal point)** $(c_x, c_y)$, tức điểm ảnh ứng với hướng nhìn thẳng về phía trước.

Trong [hệ toạ độ của máy ảnh](concept:rigid-transform), $x$ hướng sang phải, $y$ hướng xuống và $z$ hướng ra phía trước. Điểm $(X, Y, Z)$ có **toạ độ chuẩn hoá (normalised coordinates)** $x = X/Z$ và $y = Y/Z$: đó là nơi tia nhìn tới điểm này cắt mặt phẳng ở độ sâu 1. Khi đó

$$
u = f_x \, x + c_x \qquad v = f_y \, y + c_y
$$

$$
x = \frac{u - c_x}{f_x} \qquad y = \frac{v - c_y}{f_y}
$$

![Nhìn từ trên xuống, với $f_x = 100$ và $c_x = 50$: tia nhìn cắt độ sâu 1 tại $x = 0.3$, tức là $u = 100 \cdot 0.3 + 50 = 80$.](figure:ray)

Vậy $f_x$ là số điểm ảnh ứng với một đơn vị của $x$. Trong [toạ độ thuần nhất](concept:homogeneous-coordinates), một ma trận làm cả hai phép tính cho $u$ và $v$:

$$
\begin{bmatrix} u \\ v \\ 1 \end{bmatrix} = K \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} \qquad K = \begin{bmatrix} f_x & 0 & c_x \\ 0 & f_y & c_y \\ 0 & 0 & 1 \end{bmatrix}
$$

Số 0 cạnh $f_x$ là **độ xiên (skew)**. Ít máy ảnh có số khác 0 ở đó.

**Chỗ dễ sai.** Từ một điểm ảnh chỉ tìm lại được một hướng, không phải một điểm: mọi điểm trên tia đều rơi vào điểm ảnh đó. Ngoài ra, tiêu cự ở đây tính bằng điểm ảnh, không phải milimét: thu ảnh còn một nửa thì tiêu cự cũng còn một nửa.""",
}

WORDS = {
    "en": {"camera": "camera", "depth": "depth 1", "ahead": "straight ahead"},
    "vi": {"camera": "máy ảnh", "depth": "độ sâu 1", "ahead": "nhìn thẳng"},
}

F, C, X = 100, 50, 0.3  # focal length and centre in pixels, and the ray's x at depth 1


def figures(p, lang):
    """The camera from above: one ray, and the plane at depth 1 with x and the pixels u on the same line."""
    w, unit = WORDS[lang], 230  # drawn pixels to one unit of x and of z
    cam, plane = (170, 292), 292 - 150
    f = canvas(352, 316)
    at = lambda x: (cam[0] + x * unit, plane)
    end = lambda x, y: (cam[0] + (cam[1] - y) / (cam[1] - plane) * x * unit, y)
    f.polygon([cam, at(-0.5), at(0.5)], "gray", opacity=0.07, stroke=False)
    f.arrow(cam, (cam[0], 40), "gray", width=1.4, dashed=True)
    f.label((cam[0], 40), "z", "gray", offset=(-12, 4))
    f.note((cam[0], 24), w["ahead"])
    f.segment(at(-0.5), at(0.5), "ink", width=2)
    f.note(at(-0.5), w["depth"], offset=(-6, 0), anchor="end")
    for x in (-0.5, 0, 0.5):
        f.segment((at(x)[0], plane - 4), (at(x)[0], plane + 4), "ink", width=1.4)
        f.note(at(x), f"${x:g}$", "blue", offset=(-12 if x == 0 else 0, -15))
        f.note(at(x), f"{F * x + C:g}", "orange", offset=(-12 if x == 0 else 0, 15))
    f.label(at(0.5), "x", "blue", offset=(26, -15))
    f.label(at(0.5), "u", "orange", offset=(26, 14))
    f.note(at(X), f"{X:g}", "blue", offset=(-12, -15))
    f.note(at(X), f"{F * X + C:g}", "orange", offset=(8, 15))
    f.segment(cam, end(X, 52), "ink", width=1.8)
    f.point(end(X, 52), color="ink", r=4.4)
    f.label(end(X, 52), "(X, Y, Z)", offset=(0, -16))
    f.point(at(X), color="green", r=4.4)
    f.point(cam, color="ink", r=4.4)
    f.note(cam, w["camera"], "ink", offset=(12, 6), anchor="start")
    return {"ray": f}

"""image-gradients: how fast the gray value changes to the right and downwards, by Sobel, with its strength and direction."""
import math

from draw import canvas, grey

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Image gradient", "vi": "Gradient của ảnh"}
ALSO = ["Sobel", "Sobel operator", "Sobel kernel", "gradient magnitude", "gradient direction", "image derivative",
        "edge strength", "central difference"]

TEXT = {
    "en": r"""The **gradient** of an image at a pixel is $(I_x, I_y)$, or $(g_x, g_y)$: how fast the gray value grows to the right and downwards. A negative number means that it falls.

The **Sobel** kernels measure it, laid over the pixel [without a flip](concept:convolution-2d): $G_x$ gives $I_x$, right minus left, and $G_y$ gives $I_y$, below minus above. With edge replication, copy the nearest border pixel outside the image.

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

![Gray values around a pixel, and its gradient by Sobel.](figure:window)

- **Strength** (magnitude): $\sqrt{I_x^2 + I_y^2}$, here 40.
- **Direction**: the angle $\operatorname{atan2}(I_y, I_x)$. In this ramp, the arrow points toward brighter values, at a **right angle** to the dashed line of equal brightness.

**The trap.** Scales differ. Half the difference of the left and right neighbours, $(21 - 13)/2 = 4$, is the change per pixel. Sobel gives $I_x = 32$ here, 8 times as much.""",
    "vi": r"""**Gradient** của ảnh tại một điểm ảnh là $(I_x, I_y)$, hay $(g_x, g_y)$: mức xám tăng nhanh bao nhiêu khi đi sang phải và khi đi xuống. Số âm nghĩa là mức xám giảm.

Hai kernel **Sobel** đo gradient khi được đặt lên điểm ảnh, [không lật](concept:convolution-2d): $G_x$ cho $I_x$, tức bên phải trừ bên trái, còn $G_y$ cho $I_y$, tức bên dưới trừ bên trên. Nếu dùng đệm lặp biên, lấy điểm ảnh biên gần nhất cho mỗi vị trí ngoài ảnh.

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

![Mức xám quanh một điểm ảnh, và gradient tại đó tính bằng Sobel.](figure:window)

- **Độ lớn (magnitude)**: $\sqrt{I_x^2 + I_y^2}$, ở đây là 40.
- **Hướng**: góc $\operatorname{atan2}(I_y, I_x)$. Trong dải chuyển sáng này, mũi tên chỉ về phía sáng hơn và **vuông góc** với nét đứt nối các điểm cùng độ sáng.

**Chỗ dễ sai.** Mỗi cách đo có một thang riêng. Nửa hiệu của hai điểm ảnh bên phải và bên trái, $(21 - 13)/2 = 4$, là mức thay đổi trên mỗi điểm ảnh. Còn Sobel cho $I_x = 32$ ở đây, gấp 8 lần.""",
}

WORDS = {
    "en": {"band": "same brightness", "dark": "darker", "bright": "brighter"},
    "vi": {"band": "cùng độ sáng", "dark": "tối hơn", "bright": "sáng hơn"},
}

WINDOW = [[10, 14, 18],
          [13, 17, 21],
          [16, 20, 24]]
GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]


def figures(p, lang):
    """The gray values of a window, and beside it the two numbers, the arrow they make and a line of equal brightness."""
    w, near, cell = WORDS[lang], range(3), 40
    gx = sum(GX[i][j] * WINDOW[i][j] for i in near for j in near)
    gy = sum(GX[j][i] * WINDOW[i][j] for i in near for j in near)
    f = canvas(352, 160)
    top = 26
    f.matrix(WINDOW, at=(4, top), cell=cell, brackets=False, shade=1, outline=((1, 1), (1, 1)),
             fills={(i, j): grey(WINDOW[i][j] - 6, 20) for i in near for j in near})
    start, step = (206, 62), 2.4
    tip = (start[0] + gx * step, start[1] + gy * step)
    ux, uy = gx / math.hypot(gx, gy), gy / math.hypot(gx, gy)
    ends = [(start[0] + t * uy, start[1] - t * ux) for t in (-62, 62)]
    f.segment(*ends, "ink", width=1.6, dashed=True)
    f.note(ends[1], w["band"], "ink", offset=(8, 2), anchor="start")
    f.segment((tip[0], start[1]), tip, "light", width=1.2, dashed=True)
    f.segment((start[0], tip[1]), tip, "light", width=1.2, dashed=True)
    f.arrow(start, (tip[0], start[1]), "blue", width=2.4)
    f.arrow(start, (start[0], tip[1]), "orange", width=2.4)
    f.arrow(start, tip, "green", width=2.8)
    f.point(start, color="purple", r=3.6)
    f.label((tip[0], start[1]), f"I_x = {gx}", "blue", offset=(8, 0), anchor="start")
    f.label((start[0], tip[1]), f"I_y = {gy}", "orange", offset=(0, 16))
    f.label(tip, f"{math.hypot(gx, gy):g}", "green", offset=(10, 6), anchor="start")
    f.note((start[0] - 8, start[1] - 30), w["dark"], "gray", anchor="end")
    f.note((tip[0] + 6, tip[1] + 26), w["bright"], "gray")
    return {"window": f}

"""cross-correlation: a kernel slid over an image, multiplied cell by cell and added; convolution flips it."""
from draw import canvas, grey

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Cross-correlation", "vi": "Tương quan chéo (cross-correlation)"}
ALSO = ["convolution", "kernel", "filter", "sliding window"]

TEXT = {
    "en": r"""**Cross-correlation** slides a small grid of weights, the **kernel**, over an image. At each place, the output is the sum of pixel times weight.

For a 3×3 kernel $k$ on an image $x$, with $a$ and $b$ going from $-1$ to $1$ around the kernel's centre:

$$
y[i, j] = \sum_{a, b} k[a, b] \cdot x[i + a,\ j + b]
$$

![$1 \cdot 2 + 2 \cdot 4 + 3 \cdot 1 = 13$: from the window (purple) to one place of the output (green).](figure:one_window)

One white pixel (1) on black gives the kernel turned by half a turn.

**At the border** the kernel sticks out of the image. Either keep only the places where it fits, as in the picture, and the output is smaller, or add pixels around the image (**padding**). The page says which.

**The trap.** **Convolution** is the same with the kernel flipped first, top to bottom and left to right: here the diagonal 1, 2, 3 becomes 3, 2, 1. If that leaves the kernel unchanged, as with a [Gaussian blur](concept:gaussian-kernel), the two agree. The "convolution" of neural networks does not flip.""",
    "vi": r"""**Tương quan chéo** trượt một bảng trọng số nhỏ, gọi là **kernel**, trên ảnh. Tại mỗi vị trí, kết quả là tổng các điểm ảnh nằm dưới kernel, mỗi điểm nhân với trọng số tương ứng.

Với kernel $k$ cỡ 3×3 và ảnh $x$, trong đó $a$ và $b$ chạy từ $-1$ đến $1$ quanh tâm của kernel:

$$
y[i, j] = \sum_{a, b} k[a, b] \cdot x[i + a,\ j + b]
$$

![$1 \cdot 2 + 2 \cdot 4 + 3 \cdot 1 = 13$: từ cửa sổ (tím) đến một vị trí của kết quả (xanh lá).](figure:one_window)

Một điểm ảnh trắng (1) duy nhất trên nền đen cho ra kernel quay nửa vòng.

**Ở biên ảnh**, kernel thò ra ngoài. Khi đó, hoặc chỉ giữ những vị trí mà kernel nằm trọn trong ảnh, như trong hình (kết quả nhỏ hơn ảnh), hoặc thêm điểm ảnh quanh ảnh, gọi là **phần đệm (padding)**. Mỗi trang sẽ nói rõ dùng cách nào.

**Chỗ dễ sai.** **Tích chập (convolution)** cũng làm như vậy, nhưng lật kernel trước, cả trên xuống dưới lẫn trái sang phải: ở đây đường chéo 1, 2, 3 thành 3, 2, 1. Nếu lật xong kernel không đổi, như kernel [làm mờ Gauss](concept:gaussian-kernel), hai phép cho cùng kết quả. "Convolution" trong mạng nơ-ron thì không lật kernel.""",
}

WORDS = {
    "en": {"image": "image", "kernel": "kernel", "output": "output"},
    "vi": {"image": "ảnh", "kernel": "kernel", "output": "kết quả"},
}

IMAGE = [[1, 0, 2, 5, 3],
         [3, 2, 6, 1, 0],
         [0, 5, 4, 2, 7],
         [2, 1, 3, 1, 4],
         [6, 0, 2, 5, 1]]
KERNEL = [[1, 0, 0],
          [0, 2, 0],
          [0, 0, 3]]
SPOT = (1, 1)  # the window's top left pixel, and so its cell in the output


def figures(p, lang):
    """The image with one window, the kernel, and the output at every place where the kernel fits."""
    words, near = WORDS[lang], range(3)
    out = [[sum(KERNEL[a][b] * IMAGE[i + a][j + b] for a in near for b in near) for j in near] for i in near]
    cell, gap, top = 25, 28, 26
    f = canvas(11 * cell + 2 * gap + 12, top + 5 * cell + 6)
    mid = top + 2.5 * cell
    left = [6, 6 + 5 * cell + gap, 6 + 8 * cell + 2 * gap]
    (r, c), upper = SPOT, mid - 1.5 * cell
    f.matrix(IMAGE, at=(left[0], top), cell=cell, brackets=False, shade=1, outline=((r, c), (r + 2, c + 2)),
             fills={(i, j): grey(v, 7, dark=205) for i, row in enumerate(IMAGE) for j, v in enumerate(row)})
    f.matrix(KERNEL, at=(left[1], upper), cell=cell, brackets=False,
             fills={(i, j): "blue" for i in near for j in near if KERNEL[i][j]},
             dim=[(i, j) for i in near for j in near if not KERNEL[i][j]])
    f.matrix(out, at=(left[2], upper), cell=cell, brackets=False, fills={SPOT: "green"}, strong=[SPOT],
             dim=[(i, j) for i in near for j in near if (i, j) != SPOT])
    f.label((left[1] - gap / 2, mid), "\\times", "gray")
    f.label((left[2] - gap / 2, mid), "=", "gray")
    f.note((left[0] + 2.5 * cell, top - 14), words["image"], "ink")
    f.note((left[1] + 1.5 * cell, upper - 14), words["kernel"], "ink")
    f.note((left[2] + 1.5 * cell, upper - 14), words["output"], "ink")
    return {"one_window": f}

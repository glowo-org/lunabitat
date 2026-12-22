"""clip: a value kept inside an interval."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Clip", "vi": "Clip"}
ALSO = ["clamp", "saturate"]

TEXT = {
    "en": r"""To **clip** (or clamp) a value to an interval $[a, b]$ is to keep it inside: below $a$ it becomes $a$, above $b$ it becomes $b$, and between them it does not change.

$$
\operatorname{clip}(x, a, b) = \min(\max(x, a),\ b)
$$

![Three values clipped to the interval from 0 to 1 (green).](figure:interval)

In numpy, `np.clip(x, a, b)` does this to every entry of an array.

**The trap.** Clipping loses information: 1.7 and 5 both become 1, and nothing tells them apart afterwards.

On images, clip before you convert to 8 bits. In numpy, `astype(np.uint8)` does not stop at 255, it starts again from 0: an integer 260 becomes 4.""",
    "vi": r"""**Clip** (hay clamp) một giá trị vào khoảng $[a, b]$ là giữ nó trong khoảng đó: nhỏ hơn $a$ thì thành $a$, lớn hơn $b$ thì thành $b$, còn nằm giữa thì giữ nguyên.

$$
\operatorname{clip}(x, a, b) = \min(\max(x, a),\ b)
$$

![Ba giá trị được clip vào khoảng từ 0 đến 1 (xanh lá).](figure:interval)

Trong numpy, `np.clip(x, a, b)` làm việc này với từng phần tử của mảng.

**Chỗ dễ sai.** Clip làm mất thông tin: 1.7 và 5 đều thành 1, và sau đó không còn cách nào phân biệt chúng.

Với ảnh, hãy clip trước khi chuyển sang 8 bit. Trong numpy, `astype(np.uint8)` không dừng ở 255 mà đếm lại từ 0: số nguyên 260 thành 4.""",
}

VALUES = [-0.4, 0.6, 1.7]


def figures(p, lang):
    """Values on the upper line, and where clipping to [0, 1] puts them on the lower one."""
    f = canvas(344, 122)
    top, below = 30, 90
    x = lambda v: 86 + v * 130
    f.polygon([(x(0), top - 8), (x(1), top - 8), (x(1), below + 8), (x(0), below + 8)], "green", opacity=0.12, stroke=False)
    for y in (top, below):
        f.segment((16, y), (328, y), "light", width=1.6)
    for v in VALUES:
        out = min(max(v, 0), 1)
        ink = "blue" if out == v else "orange"
        f.arrow((x(v), top), (x(out), below - 6), ink, width=1.8)
        f.point((x(v), top), color=ink, r=4)
        f.point((x(out), below), color=ink, r=4)
        f.note((x(v), top), f"{v:g}".replace("-", "−"), ink, offset=(0, -17))
        f.note((x(out), below), f"{out:g}", ink, offset=(0, 19))
    return {"interval": f}

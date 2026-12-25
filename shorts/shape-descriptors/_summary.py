"""shape-descriptors, in short: what See why opens, with the share of its circle that each of three shapes fills."""
import math

from draw import canvas

COMPOSER = "Opus 5.6"

TITLE = {"en": "Shape descriptors", "vi": "Số đo hình dạng (shape descriptor)"}
ALSO = ["shape features", "invariant feature", "shape invariants", "circularity", "compactness"]

TEXT = {
    "en": r"""A **shape descriptor** is a number that tells shapes apart and ignores their place, size and rotation.

- **Place**: measure from the [centroid](concept:image-moments).
- **Rotation**: use areas and distances. A box along rows and columns changes.
- **Size**: lengths × 2 means areas × 4, so divide an area by a length **squared**.

With $N$ pixels, the farthest at distance $r$ from the centroid, $N / (\pi r^2)$ is how much of the circle around it the shape fills:

![](figure:shares)

**The trap.** Pixels make edges rough, so values vary a little.""",
    "vi": r"""**Số đo hình dạng** là một con số giúp phân biệt các hình, bất kể vị trí, kích thước hay góc xoay.

- **Vị trí**: đo từ [trọng tâm](concept:image-moments).
- **Góc xoay**: dùng diện tích và khoảng cách. Hộp bao theo hàng và cột thì thay đổi.
- **Kích thước**: độ dài gấp 2 thì diện tích gấp 4, nên hãy chia diện tích cho **bình phương** của độ dài.

Hình có $N$ điểm ảnh, điểm xa nhất cách trọng tâm một khoảng $r$. Khi đó $N / (\pi r^2)$ là phần hình tròn bao quanh mà nó lấp đầy:

![](figure:shares)

**Chỗ dễ sai.** Hình ghép từ điểm ảnh nên cạnh không nhẵn, giá trị dao động một chút.""",
}

RADIUS = 48  # of the circle around each shape
#: Corners of each shape (0 is the circle itself), and its turn in degrees.
SHAPES = [(0, 0), (4, 20), (3, -70)]


def _ring(centre, n, turn=0.0):
    """n points evenly spaced on the circle: the corners of a regular polygon, or with many the circle itself."""
    return [(centre[0] + RADIUS * math.cos(math.radians(turn + 360 * k / n)),
             centre[1] + RADIUS * math.sin(math.radians(turn + 360 * k / n))) for k in range(n)]


def share(corners: int) -> float:
    """The part of its circle that a regular polygon fills: n triangles with two sides r and the angle 2 pi / n."""
    return corners * math.sin(2 * math.pi / corners) / (2 * math.pi) if corners else 1.0


def figures(p, lang):
    """A circle, a square and a triangle, each in the smallest circle around its centroid, with the share it fills."""
    gap = 24
    f = canvas(6 * RADIUS + 2 * gap + 8, 2 * RADIUS + 32)
    for k, (corners, turn) in enumerate(SHAPES):
        at = (4 + RADIUS + k * (2 * RADIUS + gap), 4 + RADIUS)
        circle = _ring(at, 120)
        f.polygon(circle, "gray", opacity=0.16, stroke=False)
        f.polygon(_ring(at, corners, turn) if corners else circle, "blue", opacity=0.6, stroke=False)
        f.polygon(circle, "purple", opacity=0, width=1.6, dashed=True)
        f.point(at, color="ink", r=2.2)
        f.note((at[0], at[1] + RADIUS + 17), f"{share(corners):.2f}", "ink")
    return {"shares": f}

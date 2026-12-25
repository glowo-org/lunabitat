"""rigid-transform: R X + t, as a motion and as a change of frame, and why t is not where the camera is."""
from draw import Plane

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Rigid transform", "vi": "Phép biến đổi cứng (rigid transform)"}
ALSO = ["rotation matrix", "extrinsics", "camera pose", "change of frame", "rigid motion"]

TEXT = {
    "en": r"""A **rigid transform** moves things without changing their shape or size. It is a rotation, then a shift:

$$
X' = R X + t
$$

The **rotation matrix** $R$ (3×3) turns space about the origin: its columns are [where the axis arrows land](concept:plane-transformations), still of length 1 and perpendicular, never mirrored. Lengths and angles stay as they are.

**The second reading.** The point stays, and $X'$ is the same point in the coordinates of another frame: from world to camera, from robot to hand.

![In the plane: one point, $(3, 6)$ in the world (blue) and $(1, 3)$ for the camera (orange).](figure:two_frames)

Here $R = \begin{bmatrix} 0.8 & 0.6 \\ -0.6 & 0.8 \end{bmatrix}$ and $t = (-5, 0)$; the rows of $R$ are the camera's axes. [Multiplying](concept:matrix-vector-product) gives $R X = (6, 3)$, and adding $t$ gives $(1, 3)$.

**The trap.** $t$ is added after the rotation, so it is not the camera's position $C$. The camera is at the origin of its own frame, so $R C + t = 0$ and $C = -R^\top t$, here $(4, 3)$. If $R$ and $t$ go from camera to world, $t$ is the position.""",
    "vi": r"""**Phép biến đổi cứng**, hay phép dời hình, di chuyển vật mà không làm đổi hình dạng hay kích thước của nó. Nó gồm một phép quay, rồi một phép tịnh tiến:

$$
X' = R X + t
$$

**Ma trận quay** $R$ (3×3) quay không gian quanh gốc toạ độ: các cột của nó là [nơi các vectơ đơn vị trên trục rơi vào](concept:plane-transformations), vẫn dài 1 và vuông góc với nhau, không bị lật như soi gương. Độ dài và góc giữ nguyên.

**Cách đọc thứ hai.** Điểm đứng yên, còn $X'$ là chính điểm đó trong một hệ toạ độ khác: từ thế giới sang máy ảnh, từ robot sang bàn tay của nó.

![Trong mặt phẳng: cùng một điểm, là $(3, 6)$ trong thế giới (xanh dương) và $(1, 3)$ đối với máy ảnh (cam).](figure:two_frames)

Ở đây $R = \begin{bmatrix} 0.8 & 0.6 \\ -0.6 & 0.8 \end{bmatrix}$ và $t = (-5, 0)$; các hàng của $R$ là các trục của máy ảnh. [Nhân ma trận](concept:matrix-vector-product) được $R X = (6, 3)$, cộng thêm $t$ được $(1, 3)$.

**Chỗ dễ sai.** $t$ được cộng sau khi quay, nên nó không phải là vị trí $C$ của máy ảnh. Máy ảnh nằm ở gốc hệ toạ độ của chính nó, nên $R C + t = 0$ và $C = -R^\top t$ ($R^\top$ là chuyển vị của $R$), ở đây là $(4, 3)$. Nếu $R$ và $t$ đi từ máy ảnh sang thế giới thì $t$ chính là vị trí đó.""",
}

WORDS = {
    "en": {"world": "world", "camera": "camera"},
    "vi": {"world": "thế giới", "camera": "máy ảnh"},
}

R, T = [[0.8, 0.6], [-0.6, 0.8]], (-5, 0)
POINT = (3, 6)


def figures(p, lang):
    """One point with its two coordinates in the world's frame and in the camera's."""
    words = WORDS[lang]
    centre = tuple(-(R[0][k] * T[0] + R[1][k] * T[1]) for k in (0, 1))  # -R^T t
    seen = [sum(R[i][k] * POINT[k] for k in (0, 1)) + T[i] for i in (0, 1)]
    along = lambda i, d: (centre[0] + d * R[i][0], centre[1] + d * R[i][1])  # the rows of R are the camera's axes
    f = Plane(x=(-0.6, 7.6), y=(-0.6, 7.2), scale=40, pad=6)
    f.grid()
    f.arrow((0, 0), (7.2, 0), "blue", width=2)
    f.arrow((0, 0), (0, 7), "blue", width=2)
    f.arrow(centre, along(0, 3.2), "orange", width=2)
    f.arrow(centre, along(1, 4.6), "orange", width=2)
    for foot in ((POINT[0], 0), (0, POINT[1])):
        f.segment(POINT, foot, "blue", width=1.4, dashed=True)
    for i in (0, 1):
        f.segment(POINT, along(i, seen[i]), "orange", width=1.4, dashed=True)
    f.label((POINT[0], 0), f"{POINT[0]:g}", "blue", offset=(0, 14))
    f.label((0, POINT[1]), f"{POINT[1]:g}", "blue", offset=(-13, 0))
    f.label(along(0, seen[0]), f"{seen[0]:g}", "orange", offset=(8, 13))
    f.label(along(1, seen[1]), f"{seen[1]:g}", "orange", offset=(-11, 9))
    f.point((0, 0), color="blue", r=4)
    f.point(centre, color="orange", r=4)
    f.point(POINT, color="ink", r=4.6)
    f.label(POINT, "X", offset=(12, -12))
    for tip, name, ink, offset in (((7.2, 0), "x", "blue", (0, 14)), ((0, 7), "y", "blue", (-13, 2)),
                                   (along(0, 3.2), "x'", "orange", (4, 15)), (along(1, 4.6), "y'", "orange", (-13, 6))):
        f.label(tip, name, ink, offset=offset)
    f.note((0, 0), words["world"], "blue", offset=(10, -12), anchor="start")
    f.note(centre, words["camera"], "orange", offset=(0, 17))
    return {"two_frames": f}

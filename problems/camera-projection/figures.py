"""Figures of camera-projection (D-020). The problem has no variants: every function gets p = None.

Camera coordinates as in the statement: x right, y down, z forward. The pages of
where-the-camera-stands use the same colours: blue is the camera's x axis, orange its y axis, teal
its z axis (the depth); green is the point that is followed into the image, purple a second point,
nearer to the camera; gray are the world's axes and guides.

One scene serves the first two figures, with the K of the statement's example: the point X on the
ground at POINT, seen by a camera at the height 0.8. `_project` computes every number drawn.
"""
from draw import Camera, Plane, Space, row

K = ((100, 0, 50), (0, 100, 40), (0, 0, 1))           # the K of the statement's example
IMAGE = (100, 80)                                     # the image drawn for it: c is its middle
R = ((0.8, 0.6, 0.0), (0.0, 0.0, -1.0), (-0.6, 0.8, 0.0))  # rows: the camera's axes in the world (z_w is up)
CENTRE = (3.6, 0.2, 0.8)                              # the camera, so t = -R C = (-3, 0.8, 2)
POINT = (2, 4, 0)                                     # X in the world; (1, 0.8, 4) in the camera
TURN, TILT = -60, 28                                  # the side from which X's path and its ray stand apart
NEAR_Z = 2                                            # the second point of the side view: half the depth

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"space": "in space", "image": "in the image: $u$ to the right, $v$ down",
           "camera": "camera", "plane": "image plane", "ground": "ground",
           "focal": "focal lengths $f_x = f_y = {}$", "principal": "principal point $(c_x, c_y) = ({}, {})$",
           "skew": "skew $s = {}$"},
    "vi": {"space": "trong không gian", "image": "trong ảnh: $u$ sang phải, $v$ xuống dưới",
           "camera": "máy ảnh", "plane": "mặt phẳng ảnh", "ground": "mặt đất",
           "focal": "tiêu cự $f_x = f_y = {}$", "principal": "điểm chính $(c_x, c_y) = ({}, {})$",
           "skew": "độ xiên $s = {}$"},
}


def _apply(A, v):
    return tuple(sum(a * b for a, b in zip(line, v)) for line in A)


def _to_camera(q):
    turned, centre = _apply(R, q), _apply(R, CENTRE)
    return tuple(round(a - b, 9) for a, b in zip(turned, centre))


def _project(q, k=K):
    """A point in camera coordinates -> its pixel."""
    u, v, w = _apply(k, q)
    return u / w, v / w


def _along(start, *steps):
    """`start` plus each (length, direction) of `steps`."""
    return tuple(start[i] + sum(n * d[i] for n, d in steps) for i in range(3))


def _frame(scale):
    """An empty image in pixel coordinates, (0, 0) at its top left corner, with the principal point of K."""
    w, h = IMAGE
    f = Plane((-16, w + 4), (-12, h + 4), y_down=True, scale=scale, pad=4)
    f.polygon([(0, 0), (w, 0), (w, h), (0, h)], "gray", opacity=0.07, width=1.4)
    for u in (0, K[0][2], w):
        f.note((u, 0), str(u), "gray", offset=(0, -10))
    for v in (K[1][2], h):
        f.note((0, v), str(v), "gray", offset=(-6, 0), anchor="end")
    return f


def point_to_pixel(p, lang="en"):
    """Left: the scene in the world's frame, on a ground of unit squares. The way from the camera to X,
    4 forward, 1 right, 0.8 down, is X in camera coordinates; the straight ray crosses the image on the
    plane at distance 1. Right: that image, with the pixel of X."""
    words = WORDS[lang]
    (fx, _, cx), (_, fy, cy), _ = K
    sides = ((-cx / fx, (IMAGE[0] - cx) / fx), (-cy / fy, (IMAGE[1] - cy) / fy))
    cam = Camera(CENTRE, R, image=sides)  # so that the ray crosses the image at its pixel
    Xc = _to_camera(POINT)
    ahead = _along(CENTRE, (Xc[2], R[2]))
    beside = _along(ahead, (Xc[0], R[0]))
    hit = _along(CENTRE, (1, R[2]), (Xc[0] / Xc[2], R[0]), (Xc[1] / Xc[2], R[1]))
    ends = [(1.5, 0, 0), (0, 1.5, 0), (0, 0, 1.3)]
    gx, gy = (0, 5), (0, 5)
    ground = [(a, b, 0) for a in gx for b in gy]
    f = Space((0, 5), (0, 5), (0, 1.6), turn=TURN, tilt=TILT, scale=62, pad=20,
              fit=ground + cam.points + [beside, ahead, (0, 0, 1.6)])
    for k in range(gx[0], gx[1] + 1):
        f.segment((k, gy[0], 0), (k, gy[1], 0), "light", width=1)
    for k in range(gy[0], gy[1] + 1):
        f.segment((gx[0], k, 0), (gx[1], k, 0), "light", width=1)
    for end in ends:
        f.arrow((0, 0, 0), end, "gray", width=1.8)
    lines = f.camera(cam)
    f.segment(CENTRE, ahead, "teal", width=1.8, dashed=True)
    f.segment(ahead, beside, "blue", width=1.8, dashed=True)
    f.segment(beside, POINT, "orange", width=1.8, dashed=True)
    f.segment(CENTRE, POINT, "green", width=2.2)
    f.point(CENTRE, color="ink", r=3.6)
    f.point(POINT, color="green", r=4.6)
    f.point(hit, color="green", r=3.6)
    lines = lines + [(CENTRE, ahead), (ahead, beside), (beside, POINT), (CENTRE, POINT)]
    lines += [((0, 0, 0), e) for e in ends]
    for end, name in zip(ends, ("x_w", "y_w", "z_w")):
        f.label(end, name, "gray", **f.place(end, name, lines))
    f.label(POINT, "X", "green", **f.place(POINT, "X", lines))
    for a, b, n, colour in ((CENTRE, ahead, Xc[2], "teal"), (ahead, beside, Xc[0], "blue"), (beside, POINT, Xc[1], "orange")):
        t = 0.62 if colour == "teal" else 0.5
        at = tuple(s + t * (e - s) for s, e in zip(a, b))
        spot = {"offset": (4, -12)} if colour == "blue" else f.place(at, f"{n:g}", lines)  # over its own line
        f.label(at, f"{n:g}", colour, **spot)
    f.note(CENTRE, words["camera"], "ink", **f.place(CENTRE, words["camera"], lines))

    g = _frame(2.1)
    u, v = _project(Xc)
    g.segment((u, 0), (u, v), "green", width=1.2, dashed=True)
    g.segment((0, v), (u, v), "green", width=1.2, dashed=True)
    g.note((u, 0), f"{u:g}", "green", offset=(0, -10))
    g.note((0, v), f"{v:g}", "green", offset=(-6, 0), anchor="end")
    g.point((u, v), color="green", r=4.6)
    g.note((u, v), f"$({u:g}, {v:g})$", "green", offset=(0, 15))
    return row(f, g, gap=30, captions=[words["space"], words["image"]])


def from_the_side(p, lang="en"):
    """The camera of `point_to_pixel` from its side: z to the right, y down. Two posts of the same
    height, from the camera's level to the ground, at the depths 2 and 4; their feet are seen through
    the plane at distance 1 at y = Y / Z."""
    words = WORDS[lang]
    _, Y, far = _to_camera(POINT)
    f = Plane((-0.55, far + 0.75), (-0.42, Y + 0.32), y_down=True, scale=138, pad=10)
    O = (0, 0)
    f.polygon([O, (far, 0), (far, Y)], "green", opacity=0.07, stroke=False)
    f.polygon([O, (1, 0), (1, Y / far)], "green", opacity=0.3, stroke=False)
    f.segment((-0.45, Y), (far + 0.65, Y), "gray", width=1.2)
    f.note((far + 0.65, Y), words["ground"], "gray", offset=(0, 14), anchor="end")
    f.arrow(O, (far + 0.6, 0), "teal", width=1.8)
    f.label((far + 0.6, 0), "Z_c", "teal", offset=(15, 0))
    f.arrow(O, (0, 0.45), "orange", width=1.8)
    f.label((0, 0.45), "Y_c", "orange", offset=(-15, 0))
    f.segment((1, -0.22), (1, 0.62), "ink", width=2)
    f.note((1, -0.22), words["plane"], "ink", offset=(0, -11))
    f.note((1, 0), "1", "ink", offset=(8, -10))
    for z, colour in ((NEAR_Z, "purple"), (far, "green")):
        y = Y / z
        f.segment(O, (z, Y), colour, width=1.5, dashed=True)
        f.segment((z, 0), (z, Y), colour, width=3.2)
        f.point((z, Y), color=colour, r=4.4)
        f.point((1, y), color=colour, r=4.2)
        f.note((z, 0), f"$Z_c = {z:g}$", colour, offset=(0, -13))
        f.note((z, 0.78 * Y), f"$Y_c = {Y:g}$", colour, offset=(8, 0), anchor="start")  # below the far post's ray
        f.note((1, y), f"$y = {y:g}$", colour, offset=(-9, 11) if z == NEAR_Z else (10, -8),
               anchor="end" if z == NEAR_Z else "start")
    f.label((far, Y), "X", "green", offset=(0, 17))
    f.point(O, color="ink", r=4)
    f.note(O, words["camera"], "ink", offset=(-4, -14))
    return f


HOUSE = ((-0.2, 0.2), (0.2, 0.2), (0.2, -0.06), (0.0, -0.24), (-0.2, -0.06))  # on the plane at distance 1


def numbers_of_k(p, lang="en"):
    """The same house on the plane at distance 1, through K (dashed) and through K with one thing
    changed (green): the focal lengths, the principal point, the skew."""
    words = WORDS[lang]
    focal, cx, cy, skew = 150, 70, 30, 100
    panels = [(((focal, 0, K[0][2]), (0, focal, K[1][2]), K[2]), words["focal"].format(focal)),
              (((K[0][0], 0, cx), (0, K[1][1], cy), K[2]), words["principal"].format(cx, cy)),
              (((K[0][0], skew, K[0][2]), K[1], K[2]), words["skew"].format(skew))]
    drawings = []
    for k, _ in panels:
        f = _frame(1.75)
        f.polygon([_project((*q, 1), k) for q in HOUSE], "green", opacity=0.22, width=1.8)
        f.polygon([_project((*q, 1)) for q in HOUSE], "gray", opacity=0, width=1.4, dashed=True)
        f.point((K[0][2], K[1][2]), color="gray", r=3)
        f.point((k[0][2], k[1][2]), color="green", r=3.8)
        drawings.append(f)
    return row(*drawings, gap=14, captions=[c for _, c in panels])

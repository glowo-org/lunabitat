"""Figures of camera-projection (D-020). The problem has no variants: every function gets p = None.

One scene serves two figures: a small house on the ground and a camera that looks at it. The world has
its z axis pointing up; the camera has the axes of OpenCV, x right, y down, z forward.

One colour for one role on every figure: blue is the camera's x axis, orange its y axis (and a height
measured along it), purple its z axis and the principal point, where that axis meets the image; green is
what lands on the image. Things of the world are drawn in ink and gray.
"""
import math

from draw import Camera, Plane, Space, row

# ---- the scene, in world coordinates
EYE = (-0.4, -7.0, 2.0)      # the camera
TARGET = (0.1, 0.0, 0.95)    # what its z axis points at
W, D, H, TOP = 1.0, 0.8, 1.2, 2.0  # the house: half its width, half its depth, its walls, its ridge
TURN_HOUSE = -18             # degrees about the vertical: the camera and the reader of `through_the_image` see the
                             # same two walls, so the picture on the image does not look mirrored


def _house():
    """The corners of the house by name, and its faces as (kind, corner names), each in order round it."""
    c, s = math.cos(math.radians(TURN_HOUSE)), math.sin(math.radians(TURN_HOUSE))

    def at(x, y, z):
        return (c * x - s * y, s * x + c * y, z)

    q = {"a": at(-W, -D, 0), "b": at(W, -D, 0), "c": at(W, D, 0), "d": at(-W, D, 0),
         "A": at(-W, -D, H), "B": at(W, -D, H), "C": at(W, D, H), "D": at(-W, D, H),
         "P": at(0, -D, TOP), "Q": at(0, D, TOP)}
    faces = [("wall", "abBPA"), ("wall", "cdDQC"), ("side", "bcCB"), ("side", "daAD"), ("roof", "BCQP"), ("roof", "DAPQ")]
    return q, faces


def _sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def _dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _unit(v):
    n = math.sqrt(_dot(v, v))
    return tuple(x / n for x in v)


def _along(p, v, k):
    return tuple(a + k * b for a, b in zip(p, v))


def _camera_axes():
    """The camera's x, y and z axes in world coordinates: the rows of R."""
    forward = _unit(_sub(TARGET, EYE))
    right = _unit(_cross(forward, (0, 0, 1)))
    return right, _cross(forward, right), forward


def _seen(sight):
    """The faces of the house turned towards an eye; `sight(q)` is the direction from the eye to q."""
    q, faces = _house()
    out = []
    for kind, names in faces:
        pts = [q[n] for n in names]
        normal = _cross(_sub(pts[1], pts[0]), _sub(pts[2], pts[1]))  # outwards: corners run anticlockwise
        if _dot(normal, sight(pts[0])) < 0:
            out.append((kind, pts))
    return out


# ---- a point, the camera, and the image between them

def through_the_image(p):
    """The house, the camera and the image in front of it. The ray from the ridge X to the camera meets
    the image at the pixel; the whole house is drawn on the image the same way."""
    turn, tilt, size = -52, 14, 2.6  # from behind the camera, so that the image is not mirrored
    axes = _camera_axes()
    right, down, forward = axes
    cam = Camera(EYE, axes, size)
    q, faces = _house()
    X = q["P"]
    origin = (1.2, -4.0, 0.0)
    ends = [_along(origin, e, 0.9) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]

    def onto(a):
        ray = _sub(a, EYE)
        return _along(EYE, ray, size / _dot(ray, forward))

    z_end = _along(EYE, forward, 4.1)
    x_end, y_end = _along(EYE, right, 1.0), _along(EYE, down, 1.0)
    f = Space(turn=turn, tilt=tilt, scale=78, pad=26,
              fit=[*cam.points, *q.values(), origin, *ends, x_end, y_end, z_end])
    a, e = math.radians(turn), math.radians(tilt)
    sight = (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e))
    lines = f.camera(cam)
    for kind, names in faces:  # the hidden edges first, faint
        pts = [q[n] for n in names]
        for s, t in zip(pts, pts[1:] + pts[:1]):
            f.segment(s, t, "light", width=1)
    for kind, pts in _seen(lambda _: sight):
        f.polygon(pts, "gray", opacity=0.2 if kind == "roof" else 0.1, stroke=False)
        for s, t in zip(pts, pts[1:] + pts[:1]):
            f.segment(s, t, "gray", width=1.4)
            lines.append((s, t))
    for kind, pts in _seen(lambda c: _sub(c, EYE)):
        f.polygon([onto(c) for c in pts], "green", opacity=0.3 if kind == "roof" else 0.14, width=1.1)
    hit = onto(X)
    f.segment(EYE, X, "ink", width=1.3, dashed=True)
    f.arrow(EYE, z_end, "purple", "z", width=1.8)
    f.arrow(EYE, x_end, "blue", width=2.2)
    f.arrow(EYE, y_end, "orange", "y", width=2.2)
    for end, name in zip(ends, ("x_w", "y_w", "z_w")):
        f.arrow(origin, end, "gray", name, width=1.5)
    lines += [(EYE, X), (EYE, z_end), (EYE, x_end), (EYE, y_end)] + [(origin, end) for end in ends]
    f.point(EYE, color="ink", r=3.4)
    f.point(X, color="ink", r=4)
    f.point(hit, color="green", r=4)
    f.label(x_end, "x", "blue", offset=(16, -1))  # between the z axis and a line of the pyramid
    f.label(X, "X", "ink", **f.place(X, "X", lines))
    f.label(hit, "(u, v)", "green", offset=(20, 12), anchor="start")  # on the image, under the ray
    return f


# ---- the division by z, from the side

def near_and_far(p):
    """The camera from the side, z to the right and y down. Two points at the same height y = 2, one at
    depth 4 and one at depth 8, and where their rays meet the image, at distance f = 2."""
    focal, y, near, far = 2, 2, 4, 8
    f = Plane(x=(-0.3, 9), y=(-0.9, 2.5), y_down=True, scale=64, pad=14)
    f.polygon([(0, 0), (near, 0), (near, y)], "gray", opacity=0.08, stroke=False)
    f.polygon([(0, 0), (far, 0), (far, y)], "gray", opacity=0.08, stroke=False)
    f.arrow((0, 0), (8.8, 0), "purple", width=1.8)
    f.label((8.8, 0), "z", "purple", offset=(10, 0))
    f.arrow((0, 0), (0, 1), "orange", width=2.2)
    f.label((0, 1), "y", "orange", offset=(0, 12))
    f.segment((focal, -0.75), (focal, 1.6), "ink", width=2)
    for z in (near, far):
        f.segment((0, 0), (z, y), "ink", width=1.2, dashed=True)
        f.segment((z, 0), (z, y), "orange", width=2.2)
        f.label((z, 0.76 * y), f"y = {y}", "orange", offset=(8, 0), anchor="start")
        f.label((z, 0), f"z = {z}", "purple", offset=(0, -14))
        f.point((z, y), color="ink", r=4)
        hit = focal * y / z
        f.point((focal, hit), color="green", r=4.2)
        f.label((focal, hit), f"{hit:g}", "green", offset=(-8, 13) if z == near else (9, -9),
                anchor="end" if z == near else "start")
    f.label((focal / 2, 0), f"f = {focal}", "ink", offset=(0, -14))
    f.point((0, 0), color="ink", r=3.4)
    return f


# ---- what K does to the picture

def _photo(focal, centre):
    """The house as a camera with this focal length and principal point sees it, on 100 x 80 pixels."""
    right, down, forward = _camera_axes()

    def pixel(a):
        v = _sub(a, EYE)
        z = _dot(v, forward)
        return (focal * _dot(v, right) / z + centre[0], focal * _dot(v, down) / z + centre[1])

    f = Plane(x=(0, 100), y=(0, 80), y_down=True, scale=2.1, pad=24)
    f.polygon([(0, 0), (100, 0), (100, 80), (0, 80)], "gray", opacity=0.04, width=1.2)
    for kind, pts in _seen(lambda c: _sub(c, EYE)):
        f.polygon([pixel(c) for c in pts], "green", opacity=0.3 if kind == "roof" else 0.14, width=1.3)
    f.segment((centre[0], 0), (centre[0], 80), "purple", width=1, dashed=True)
    f.segment((0, centre[1]), (100, centre[1]), "purple", width=1, dashed=True)
    f.point(centre, color="purple", r=4)
    f.note((centre[0], 0), str(centre[0]), "purple", offset=(0, -10))
    f.note((0, centre[1]), str(centre[1]), "purple", offset=(-6, 0), anchor="end")
    f.label((100, 0), "u", "gray", offset=(12, 0))
    f.label((0, 80), "v", "gray", offset=(0, 13))
    return f


def what_k_does(p):
    """The same house from the same place through three matrices K."""
    return row(_photo(100, (50, 40)), _photo(200, (50, 40)), _photo(100, (30, 25)), gap=12,
               captions=["$f_x = f_y = 100$", "$f_x = f_y = 200$", "$f_x = f_y = 100$"])

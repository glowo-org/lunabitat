"""The figure of fundamental-matrix (D-020, D-022). The problem has no variants: the function gets p = None.

A house photographed by two cameras. Camera 2 stands behind camera 1 and to its side, so camera 1, the
epipole, falls inside image 2. The corners are projected by each camera; the lines are F x, with F made
from the same two cameras, so that a corner of image 2 lies on its line because the geometry says so.
"""
import numpy as np

from draw import canvas

W, H, GAP, TOP = 330, 250, 44, 4  # one image, the space between the two, the edge above them
K1 = np.array([[370.0, 0, W / 2], [0, 370, H / 2], [0, 0, 1]])
K2 = np.array([[470.0, 0, W / 2], [0, 470, H / 2], [0, 0, 1]])
CAMERA_1, AIM_1 = np.array([-3.2, -1.3, -5.6]), np.array([0, -0.35, 0])  # y points down
CAMERA_2, AIM_2 = np.array([0, -3.2, -12.0]), np.array([-1.8, -0.8, -1.5])

# the house: walls 0 to 7, ridge 8 and 9; its faces, corners in order around each
CORNERS = np.array([[x, y, z] for x in (-1.5, 1.5) for y in (1, -0.7) for z in (-1, 1)] + [[-1.5, -1.8, 0], [1.5, -1.8, 0]])
FACES = [(0, 4, 6, 2), (1, 3, 7, 5), (0, 2, 8, 3, 1), (4, 5, 7, 9, 6), (2, 6, 9, 8), (3, 8, 9, 7)]
MATCHES = [(8, "blue"), (9, "orange"), (0, "teal")]

# The words drawn inside the figure, by the page's language (D-021).
WORDS = {"en": ("image 1", "image 2"), "vi": ("ảnh 1", "ảnh 2")}


def _turn(centre, target):
    """The rotation of a camera at `centre` that looks at `target`, upright; its rows are its axes."""
    z = (target - centre) / np.linalg.norm(target - centre)
    x = np.cross([0.0, 1.0, 0.0], z)
    x /= np.linalg.norm(x)
    return np.array([x, np.cross(z, x), z])


def _photo(k, turn, centre, points):
    q = (np.atleast_2d(points) - centre) @ turn.T @ k.T
    return q[:, :2] / q[:, 2:]


def views():
    """The corners in both images, the epipole of image 2, and F."""
    r1, r2 = _turn(CAMERA_1, AIM_1), _turn(CAMERA_2, AIM_2)
    r, t = r2 @ r1.T, r2 @ (CAMERA_1 - CAMERA_2)  # from the axes of camera 1 to those of camera 2
    cross = np.array([[0, -t[2], t[1]], [t[2], 0, -t[0]], [-t[1], t[0], 0]])
    f = np.linalg.inv(K2).T @ cross @ r @ np.linalg.inv(K1)
    return _photo(K1, r1, CAMERA_1, CORNERS), _photo(K2, r2, CAMERA_2, CORNERS), _photo(K2, r2, CAMERA_2, CAMERA_1)[0], f


def _seen(centre):
    """The faces turned towards a camera at `centre`."""
    middle = CORNERS.mean(0)
    for face in FACES:
        a, b, c = CORNERS[list(face[:3])]
        n = np.cross(b - a, c - a)
        n = n if n @ (a - middle) > 0 else -n
        if n @ (centre - a) > 0:
            yield face


def _across(line):
    """Where the line (a, b, c) enters and leaves an image."""
    a, b, c = line
    ends = [(x, -(a * x + c) / b) for x in (0, W) if abs(b) > 1e-12] + [(-(b * y + c) / a, y) for y in (0, H) if abs(a) > 1e-12]
    ends = sorted(p for p in ends if -1e-6 <= p[0] <= W + 1e-6 and -1e-6 <= p[1] <= H + 1e-6)
    return ends[0], ends[-1]


def three_lines(p, lang="en"):
    """Three corners in image 1; in image 2 their lines, the matches on them, and the epipole."""
    f = canvas(2 * W + GAP + 8, TOP + H + 26)
    first, second, epipole, matrix = views()
    for name, left, photo, centre in zip(WORDS[lang], (4, 4 + W + GAP), (first, second), (CAMERA_1, CAMERA_2)):
        f.polygon([(left, TOP), (left + W, TOP), (left + W, TOP + H), (left, TOP + H)], "gray", opacity=0.05, width=1)
        for face in _seen(centre):
            f.polygon([(left + x, TOP + y) for x, y in photo[list(face)]], "gray", opacity=0.13, width=1)
        f.note((left + W / 2, TOP + H + 14), name, "ink")

    def one(q):
        return 4 + q[0], TOP + q[1]

    def two(q):
        return 4 + W + GAP + q[0], TOP + q[1]

    for corner, color in MATCHES:
        a, b = _across(matrix @ np.append(first[corner], 1))
        f.segment(two(a), two(b), color, width=1.8)
        f.point(one(first[corner]), color=color, r=5)
        f.point(two(second[corner]), color=color, r=5)
    f.point(two(epipole), color="ink", r=5)
    f.label(two(epipole), "e'", offset=(0, 18))
    corner, color = MATCHES[0]
    f.label(one(first[corner]), "x", color, offset=(0, -15))
    f.label(two(second[corner]), "x'", color, offset=(0, -15))
    return f

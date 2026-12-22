"""The figure of camera-projection (D-020, D-022). The problem has no variants: the function gets p = None.

The scene is drawn in the camera's own directions: x to the right, y forward (its z axis), z up. The camera
looks level, and the fronts of the two houses are parallel to the image, so the far one, twice as deep, comes
out exactly half as large.

Blue is the camera's x axis, orange its y axis, purple its z axis; green is what lands on the image. Things of
the world are drawn in ink and gray.
"""
import math

from draw import Camera, Space

WORDS = {"en": {"world": "world", "camera": "camera", "image": "image"},
         "vi": {"world": "thế giới", "camera": "máy ảnh", "image": "ảnh"}}

EYE = (0, 0, 0)
IMAGE = 2.6             # how far the image is in front of the camera
NEAR, FAR = 4.8, 9.6    # the depths of the two houses
FRONT = [(-0.75, -0.95), (0.75, -0.95), (0.75, 0.25), (0, 1.0), (-0.75, 0.25)]  # (right, up) of a house's front
RIDGE = 3               # the corner of FRONT that is the point X


def _front(right, depth):
    return [(right + a, depth, b) for a, b in FRONT]


def _onto(q):
    """Where the ray from the camera to q meets the image."""
    return tuple(v * IMAGE / q[1] for v in q)


def through_the_image(p, lang="en"):
    """Two equal houses, one twice as deep as the other, and their pictures on the image of the camera."""
    turn, tilt = -57, 15  # from behind the camera, so that the image is not mirrored
    cam = Camera(EYE, ((1, 0, 0), (0, 0, -1), (0, 1, 0)), IMAGE)
    houses = [_front(-0.5, NEAR), _front(1.7, FAR)]
    X = houses[0][RIDGE]
    x_end, y_end, z_end = (0.9, 0, 0), (0, 0, -0.9), (0, 1.4, 0)
    origin, a = (1.6, 6.0, -1.7), math.radians(5)
    ends = [tuple(o + 0.8 * d for o, d in zip(origin, e))
            for e in ((math.cos(a), math.sin(a), 0), (-math.sin(a), math.cos(a), 0), (0, 0, 1))]
    f = Space(turn=turn, tilt=tilt, scale=62, pad=24,
              fit=[(-1.1, 0, 0), *cam.corners, *houses[0], *houses[1], origin, *ends, x_end, y_end, z_end])
    f.polygon(cam.corners, "gray", opacity=0.12, width=1.2)
    for q in cam.corners:
        f.segment(EYE, q, "gray", width=1.1)
    for house in houses:
        f.polygon(house, "gray", opacity=0.16, width=1.5)
        f.polygon([_onto(q) for q in house], "green", opacity=0.25, width=1.4)
        f.segment(EYE, house[RIDGE], "ink", width=1.3, dashed=True)
    f.arrow(EYE, z_end, "purple", width=1.8)
    f.arrow(EYE, x_end, "blue", width=2.2)
    f.arrow(EYE, y_end, "orange", "y", width=2.2)
    for end in ends:
        f.arrow(origin, end, "gray", width=1.5)
    f.point(EYE, color="ink", r=3.4)
    f.point(X, color="ink", r=4)
    f.point(_onto(X), color="green", r=4)
    f.label(z_end, "z", "purple", offset=(-2, 14))  # these two under their tips, off the other lines
    f.label(x_end, "x", "blue", offset=(-3, 15))
    f.label(X, "X", "ink", offset=(0, -14))
    f.label(_onto(X), "(u, v)", "green", offset=(-5, -11), anchor="end")
    f.note(EYE, WORDS[lang]["camera"], "ink", offset=(-10, 4), anchor="end")
    f.note(cam.corners[2], WORDS[lang]["image"], "gray", offset=(0, 14))
    f.note(origin, WORDS[lang]["world"], "gray", offset=(0, 18))
    return f

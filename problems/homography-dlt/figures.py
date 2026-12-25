"""The figure of homography-dlt (D-020, D-022). The problem has no variants: the function gets p = None.

A sheet photographed at an angle (left, white on a gray desk) and the same sheet flat (right). The four
corners are the matches. The lines are drawn on the flat sheet and taken into the photo by the homography
that the four corners fix, so they fall where a camera would put them.
"""
from draw import canvas

PHOTO = [(118, 62), (262, 46), (330, 214), (62, 250)]  # the corners in the photo, in pixels: 1, 2, 3, 4
PHOTO_W, PHOTO_H = 390, 296
FLAT_W, FLAT_H = 180, 240
FLAT_X, FLAT_Y = PHOTO_W + 130, 28  # where the flat sheet stands in the drawing
LONG, SHORT = 3, 4  # strips across and along the sheet


def _into_photo(s, t):
    """The point of the photo for the point (s, t) of the flat sheet, both from 0 to 1."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = PHOTO
    ax, ay, bx, by = x1 - x2, y1 - y2, x3 - x2, y3 - y2
    cx, cy = x0 - x1 + x2 - x3, y0 - y1 + y2 - y3
    det = ax * by - bx * ay
    g, h = (cx * by - bx * cy) / det, (ax * cy - cx * ay) / det
    w = g * s + h * t + 1
    return (((x1 - x0 + g * x1) * s + (x3 - x0 + h * x3) * t + x0) / w,
            ((y1 - y0 + g * y1) * s + (y3 - y0 + h * y3) * t + y0) / w)


def _onto_flat(s, t):
    return FLAT_X + s * FLAT_W, FLAT_Y + t * FLAT_H


def four_matches(p, lang="en"):
    """The four corners in the photo and on the flat sheet, with the lines of the sheet in both."""
    f = canvas(FLAT_X + FLAT_W + 32, PHOTO_H + 30)
    f.polygon([(0, 0), (PHOTO_W, 0), (PHOTO_W, PHOTO_H), (0, PHOTO_H)], "#e3e6eb", opacity=1, stroke=False)
    corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
    for at in (_into_photo, _onto_flat):
        f.polygon([at(*c) for c in corners], "#ffffff", opacity=1, stroke=False)
        for k in range(SHORT + 1):
            f.segment(at(0, k / SHORT), at(1, k / SHORT), "gray", width=1.2)
        for k in range(LONG + 1):
            f.segment(at(k / LONG, 0), at(k / LONG, 1), "blue", width=1.8)
        for number, (s, t) in enumerate(corners, 1):
            f.point(at(s, t), r=4.5)
            f.label(at(s, t), str(number), offset=(15 if s else -15, 9 if t else -9), upright=True)
    middle = PHOTO_H / 2
    f.arrow((PHOTO_W + 24, middle), (FLAT_X - 38, middle), "ink", width=2)
    f.label(((PHOTO_W + FLAT_X - 14) / 2, middle - 18), "H")
    f.note((PHOTO_W / 2, PHOTO_H + 15), "src", "ink")
    f.note((FLAT_X + FLAT_W / 2, PHOTO_H + 15), "dst", "ink")
    return f

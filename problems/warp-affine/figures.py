"""Figures of warp-affine (D-020). The problem has no variants: every function gets p = None.

Image coordinates throughout: x is the column (to the right), y the row (down), pixel centres at whole
numbers, so pixel (x, y) is the square from x - 0.5 to x + 0.5 and y - 0.5 to y + 0.5.

One colour for one role on every figure: blue is the first column a_1 of M (one step right in the
input), orange the second column a_2 (one step down), purple the shift column t; green is a point
pulled back into the input that gets a value, red a pixel or a point that gets none. Pixels of the
image itself are drawn in greys. In `bilinear_weights` the four colours belong to the four corners.
"""
import math

from draw import Plane, row

# A letter F of 4 x 5 pixels: one is bright, as in an image. It shows a turn, a shear or a mirror at a glance.
F_IMAGE = [[1, 1, 1, 1],
           [1, 0, 0, 0],
           [1, 1, 1, 0],
           [1, 0, 0, 0],
           [1, 0, 0, 0]]
DARK, PALE = "#4b5563", "#e5e7eb"
ROLES_M = [[1.0, 0.5, 7.5], [-0.35, 0.9, 1.6]]  # the map of `roles_of_m`: shear and turn, then a shift
HOLES_M = [[1.5, -0.5, 2.25], [0.5, 1.5, 0.25]]  # `forward_and_inverse`: grows by 1.6 and turns 18°;
# its entries are halves and its shift quarters, so every pushed centre lands a quarter of a pixel
# from the border of the output pixel it falls in, never on a border
HOLES_SIZE = 5                                      # its input is 5 x 5 pixels

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"input": "input", "output": "output",
           "forward": "forward: push input pixels with $M$",
           "inverse": "inverse: pull output pixels back with $M^{-1}$",
           "inside": "inside", "edge": "on the edge"},
    "vi": {"input": "ảnh vào", "output": "ảnh ra",
           "forward": "chiều thuận: đẩy pixel vào qua $M$",
           "inverse": "chiều ngược: kéo pixel ra về qua $M^{-1}$",
           "inside": "ở trong", "edge": "trên biên"},
}


def _apply(M, q):
    return (M[0][0] * q[0] + M[0][1] * q[1] + M[0][2], M[1][0] * q[0] + M[1][1] * q[1] + M[1][2])


def _inverse(M):
    a, b, tx = M[0]
    c, d, ty = M[1]
    det = a * d - b * c
    A = [[d / det, -b / det], [-c / det, a / det]]
    return [[A[0][0], A[0][1], -(A[0][0] * tx + A[0][1] * ty)], [A[1][0], A[1][1], -(A[1][0] * tx + A[1][1] * ty)]]


def _square(x, y, M=None):
    corners = [(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)]
    return [_apply(M, q) for q in corners] if M else corners


def _image(f, image, M=None, opacity=1.0):
    """The pixels of `image` as filled squares, carried by M when it is given."""
    for y, line in enumerate(image):
        for x, v in enumerate(line):
            f.polygon(_square(x, y, M), PALE if v else DARK, opacity=opacity, stroke=False)
    # the pixel borders, thin and white, so that single pixels stay visible, and the image's outline
    h, w = len(image), len(image[0])
    outline = [(-0.5, -0.5), (w - 0.5, -0.5), (w - 0.5, h - 0.5), (-0.5, h - 0.5)]
    f.polygon([_apply(M, q) for q in outline] if M else outline, "gray", opacity=0, width=1.2)
    for x in range(w + 1):
        a, b = (x - 0.5, -0.5), (x - 0.5, h - 0.5)
        f.segment(_apply(M, a) if M else a, _apply(M, b) if M else b, "#ffffff", width=1)
    for y in range(h + 1):
        a, b = (-0.5, y - 0.5), (w - 0.5, y - 0.5)
        f.segment(_apply(M, a) if M else a, _apply(M, b) if M else b, "#ffffff", width=1)


# ---- what the parts of M do

def _halo(f, start, v, colour):
    """An arrow with a white edge, so that it shows on dark pixels as well as on pale ones."""
    f.vector(v, "#ffffff", width=6, start=start)
    f.vector(v, colour, width=2.8, start=start)


def roles_of_m(p, lang="en"):
    """The letter F before and after ROLES_M, in one plane: the 2x2 block turns and shears the grid,
    the last column moves pixel (0, 0) to t. The directions of x and y are drawn off the image, at the
    top left, so that no axis crosses its pixels."""
    M = ROLES_M
    t = (M[0][2], M[1][2])
    a1, a2 = (M[0][0], M[1][0]), (M[0][1], M[1][1])
    f = Plane(x=(-1.6, 13.4), y=(-1.6, 6.8), y_down=True, scale=34, pad=16)
    f.grid()
    f.arrow((-1.1, -1.1), (0.6, -1.1), "gray", width=1.4)
    f.arrow((-1.1, -1.1), (-1.1, 0.6), "gray", width=1.4)
    f.label((0.6, -1.1), "x", "gray", offset=(12, 0))
    f.label((-1.1, 0.6), "y", "gray", offset=(0, 13))
    _image(f, F_IMAGE)
    _image(f, F_IMAGE, M)
    f.arrow((0, 0), t, "#ffffff", width=5)
    f.arrow((0, 0), t, "purple", width=2.2, dashed=True)
    f.label((t[0] / 2, t[1] / 2), "t", "purple", offset=(4, -14))
    _halo(f, (0, 0), (1, 0), "blue")
    _halo(f, (0, 0), (0, 1), "orange")
    _halo(f, t, a1, "blue")
    _halo(f, t, a2, "orange")
    f.label(_apply(M, (1, -0.5)), "a_1", "blue", offset=(0, -14))  # above the output's top edge, off its pixels
    f.label((t[0] + a2[0], t[1] + a2[1]), "a_2", "orange", offset=(-14, 4), anchor="end")
    f.point((0, 0), color="purple", r=3.4)
    f.point(t, color="purple", r=3.4)
    words = WORDS[lang]
    f.note((1.5, 4.5), words["input"], "ink", offset=(0, 28))
    f.note(_apply(M, (1.5, 4.5)), words["output"], "ink", offset=(0, 34))
    return f


# ---- forward mapping leaves holes, inverse mapping does not

def forward_and_inverse(p, lang="en"):
    """Left: the centres of a 5 x 5 input pushed through HOLES_M, each rounded to the output pixel it
    falls in (pale blue); output pixels inside the warped image that no input pixel reaches are red. Right: the
    centre of every output pixel inside the warped image pulled back through M^-1 into the input."""
    M, n = HOLES_M, HOLES_SIZE
    inv = _inverse(M)
    pushed = [_apply(M, (x, y)) for y in range(n) for x in range(n)]
    hit = {(round(q[0]), round(q[1])) for q in pushed}
    xs, ys = [q[0] for q in pushed], [q[1] for q in pushed]
    box_x = (math.floor(min(xs)) - 1, math.ceil(max(xs)) + 1)
    box_y = (math.floor(min(ys)) - 1, math.ceil(max(ys)) + 1)
    inside = []  # output pixels whose source lies in the input: the warped image
    for Y in range(box_y[0], box_y[1] + 1):
        for X in range(box_x[0], box_x[1] + 1):
            sx, sy = _apply(inv, (X, Y))
            if 0 <= sx <= n - 1 and 0 <= sy <= n - 1:
                inside.append((X, Y))

    scale = 26
    out = Plane(x=(box_x[0] - 0.5, box_x[1] + 0.5), y=(box_y[0] - 0.5, box_y[1] + 0.5), y_down=True, scale=scale, pad=12)
    for X in range(box_x[0], box_x[1] + 1):
        for Y in range(box_y[0], box_y[1] + 1):
            out.polygon(_square(X, Y), "light", opacity=0, width=0.8)
    for X, Y in hit:
        out.polygon(_square(X, Y), "blue", opacity=0.13, stroke=False)
    for X, Y in inside:
        if (X, Y) not in hit:
            out.polygon(_square(X, Y), "red", opacity=0.35, stroke=False)
    out.polygon([_apply(M, q) for q in ((0, 0), (n - 1, 0), (n - 1, n - 1), (0, n - 1))], "gray", opacity=0,
                width=1.2, dashed=True)
    for q in pushed:
        out.point(q, color="blue", r=3.2)

    m = 0.9  # room around the input's centres
    inp = Plane(x=(-m, n - 1 + m), y=(-m, n - 1 + m), y_down=True, scale=out.height / (n - 1 + 2 * m) * 0.96,
                pad=out.height * 0.02)
    for k in range(n):
        inp.segment((k, -m), (k, n - 1 + m), "light", width=1)
        inp.segment((-m, k), (n - 1 + m, k), "light", width=1)
    inp.polygon([(0, 0), (n - 1, 0), (n - 1, n - 1), (0, n - 1)], "gray", opacity=0, width=1.2, dashed=True)
    for y in range(n):
        for x in range(n):
            inp.point((x, y), color="gray", r=3.4, hollow=True)
    for q in inside:
        inp.point(_apply(inv, q), color="green", r=3.2)
    return row(out, inp, gap=56, captions=[WORDS[lang]["forward"], WORDS[lang]["inverse"]])


# ---- bilinear weights as areas

def bilinear_weights(p):
    """The four input pixels around a source point, and the four rectangles the point cuts their square
    into: each pixel's weight is the area of the rectangle across from it."""
    fx, fy = 0.32, 0.62
    f = Plane(x=(-0.75, 1.75), y=(-0.3, 1.3), y_down=True, scale=150, pad=8)
    corners = [((0, 0), "I[y_0, x_0]", "blue", (1, 1)), ((1, 0), "I[y_0, x_1]", "orange", (0, 1)),
               ((0, 1), "I[y_1, x_0]", "teal", (1, 0)), ((1, 1), "I[y_1, x_1]", "purple", (0, 0))]
    for (cx, cy), _, colour, (ox, oy) in corners:  # the rectangle across from the corner
        xa, xb = (fx, 1) if ox else (0, fx)
        ya, yb = (fy, 1) if oy else (0, fy)
        f.polygon([(xa, ya), (xb, ya), (xb, yb), (xa, yb)], colour, opacity=0.22, stroke=False)
    f.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], "gray", opacity=0, width=1.4)
    f.segment((fx, 0), (fx, 1), "gray", width=1, dashed=True)
    f.segment((0, fy), (1, fy), "gray", width=1, dashed=True)
    for (cx, cy), name, colour, _ in corners:
        f.point((cx, cy), color=colour, r=5)
        f.label((cx, cy), name, colour, offset=(-12 if cx == 0 else 12, -14 if cy == 0 else 14),
                anchor="end" if cx == 0 else "start")
    f.point((fx, fy), color="green", r=4.5)
    f.label((fx, fy), "(x, y)", "green", offset=(8, -12), anchor="start")
    # the four lengths along the top and the left edge
    f.label((fx / 2, 0), "f_x", "ink", offset=(0, -13))
    f.label(((fx + 1) / 2, 0), "1 - f_x", "ink", offset=(0, -13))
    f.label((0, fy / 2), "f_y", "ink", offset=(-10, 0), anchor="end")
    f.label((0, (fy + 1) / 2), "1 - f_y", "ink", offset=(-10, 0), anchor="end")
    return f


# ---- where a source point counts as inside

def inside_or_not(p, lang="en"):
    """A 4 x 3 input. The source point must lie in the dashed rectangle through the outer pixel
    centres; a point in the outer half of an edge pixel is already outside."""
    w, h = 4, 3
    image = [[1] * w for _ in range(h)]
    f = Plane(x=(-1.4, w + 0.4), y=(-1.2, h + 0.2), y_down=True, scale=60, pad=14)
    _image(f, image)
    f.polygon([(0, 0), (w - 1, 0), (w - 1, h - 1), (0, h - 1)], "green", opacity=0.08, width=1.6, dashed=True)
    for y in range(h):
        for x in range(w):
            f.point((x, y), color="gray", r=3)
    f.note((0, -0.5), "$x = 0$", "gray", offset=(0, -12))
    f.note((w - 1, -0.5), "$x = W - 1$", "gray", offset=(0, -12))
    f.note((-0.5, 0), "$y = 0$", "gray", offset=(-8, 0), anchor="end")
    f.note((-0.5, h - 1), "$y = H - 1$", "gray", offset=(-8, 0), anchor="end")
    words = WORDS[lang]
    spots = [((1.45, 0.55), "green", words["inside"]), ((w - 1, 1.55), "green", words["edge"]),
             ((w - 0.75, 0.35), "red", "0"), ((0.7, h - 0.7), "red", "0"), ((-0.9, 1.6), "red", "0")]
    for q, colour, words in spots:
        f.point(q, color=colour, r=4.5)
        f.note(q, words, colour, offset=(9, -11), anchor="start")
    return f

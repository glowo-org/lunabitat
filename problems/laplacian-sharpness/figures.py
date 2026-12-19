"""Figures of laplacian-sharpness (D-020). The problem has no variants: every function gets p = None.

One colour for one role on every figure: orange is a positive response of the Laplacian, blue a
negative one (as `image(signed=True)` draws them), purple the five pixels the kernel reads, or the
interior. The image itself is in greys, its brightness drawn as a line in ink.
"""
from draw import canvas

KERNEL = [[0, 1, 0], [1, -4, 1], [0, 1, 0]]

# `edge_blurred`: one row of an image whose rows are all alike, a jump from 0 to 0.9
EDGE = [0, 0, 0, 0, 0.9, 0.9, 0.9, 0.9]

# `three_places`: flat, an even slope (right and down), the dark side of a jump
PATCHES = [("flat", [[0.5] * 3] * 3),
           ("slope", [[0.2, 0.3, 0.4], [0.4, 0.5, 0.6], [0.6, 0.7, 0.8]]),
           ("jump", [[0.2, 0.2, 0.8]] * 3)]

# The words drawn inside the figures, by the page's language (D-021); maths labels stay as they are.
WORDS = {
    "en": {"sharp": "sharp", "once": "blurred once", "twice": "blurred twice",
           "pixels": "pixels", "brightness": "brightness", "responses": "responses",
           "mean": "mean", "variance": "variance",
           "flat": "flat", "slope": "even slope", "jump": "beside a jump", "response": "response",
           "image": "image, 5×5", "answers": "responses, 3×3"},
    "vi": {"sharp": "nét", "once": "làm mờ một lần", "twice": "làm mờ hai lần",
           "pixels": "điểm ảnh", "brightness": "độ sáng", "responses": "đáp ứng",
           "mean": "trung bình", "variance": "phương sai",
           "flat": "phẳng", "slope": "dốc đều", "jump": "sát bước nhảy", "response": "đáp ứng",
           "image": "ảnh, 5×5", "answers": "đáp ứng, 3×3"},
}


def _num(v) -> str:
    return f"{round(float(v), 4) + 0:g}".replace("-", "−")


def _laplacian(image):
    """The responses at the interior pixels."""
    return [[round(sum(KERNEL[a][b] * image[i + a][j + b] for a in range(3) for b in range(3)), 9)
             for j in range(len(image[0]) - 2)] for i in range(len(image) - 2)]


def _blur(line):
    """Every pixel of a row replaced by the mean of itself and its left and right neighbours."""
    p = [line[0], *line, line[-1]]
    return [round(sum(p[k:k + 3]) / 3, 9) for k in range(len(line))]


def _plus(f, x, y, cell):
    """The outline of the five pixels the kernel reads; (x, y) is the corner of its 3x3 square."""
    steps = [(1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (1, 1)]
    f.polygon([(x + a * cell, y + b * cell) for a, b in steps], "purple", opacity=0, width=2.6)


# ---- the same edge, sharp and blurred: pixels, brightness, responses

def edge_blurred(p, lang="en"):
    """EDGE, and the same row blurred once and twice. Under each: its brightness as a line, the
    responses as bars on one scale, and their mean and variance."""
    words = WORDS[lang]
    cell, gap, left = 29, 26, 82
    n = len(EDGE)
    wide = n * cell
    lines = [EDGE, _blur(EDGE), _blur(_blur(EDGE))]
    f = canvas(left + 3 * wide + 2 * gap + 4, 338)
    strip, low, tall, zero, unit = 28, 138, 56, 225, 56  # y of the pixels; the brightness 0 and its height; the bars
    for y, name in ((strip + cell / 2, "pixels"), (low - tall / 2, "brightness"), (zero, "responses")):
        f.note((left - 12, y), words[name], "gray", anchor="end")
    for k, (line, name) in enumerate(zip(lines, ("sharp", "once", "twice"))):
        x = left + k * (wide + gap)
        mid = lambda j: x + (j + 0.5) * cell
        f.label((x + wide / 2, 12), words[name], "ink", upright=True)
        f.image([line], at=(x, strip), cell=cell)
        f.segment((x, low), (x + wide, low), "light", width=1)
        top = [(mid(j), low - v / max(EDGE) * tall) for j, v in enumerate(line)]
        for a, b in zip(top, top[1:]):
            f.segment(a, b, "ink", width=1.8)
        for q in top:
            f.point(q, color="ink", r=2.6)

        responses = _laplacian([line] * 3)[0]
        f.segment((x + cell, zero), (x + wide - cell, zero), "gray", width=1.2)
        for j, r in enumerate(responses, start=1):
            c = "orange" if r > 0 else "blue" if r < 0 else "gray"
            if r:
                a, b = mid(j) - 0.4 * cell, mid(j) + 0.4 * cell
                f.polygon([(a, zero), (b, zero), (b, zero - r * unit), (a, zero - r * unit)], c, opacity=0.6, stroke=False)
            f.note((mid(j), zero - r * unit), _num(r), c, offset=(0, 10 if r < 0 else -10))
        mean = sum(responses) / len(responses)
        var = sum((r - mean) ** 2 for r in responses) / len(responses)
        f.note((x + wide / 2, 307), f"{words['mean']} {_num(mean)}", "gray")
        f.label((x + wide / 2, 326), f"{words['variance']} {_num(var)}", "ink", upright=True)
    return f


# ---- the sum at one pixel, in three places

def three_places(p, lang="en"):
    """The kernel on a flat patch, on an even slope and beside a jump, with the sum written out."""
    words = WORDS[lang]
    cell, gap = 46, 78
    f = canvas(30 + 3 * 3 * cell + 2 * gap + 30, 240)
    for k, (name, patch) in enumerate(PATCHES):
        x, y, w = 30 + k * (3 * cell + gap), 28, 3 * cell
        f.label((x + w / 2, 12), words[name], "ink", upright=True)
        f.image(patch, at=(x, y), cell=cell)
        _plus(f, x, y, cell)
        around = [patch[0][1], patch[2][1], patch[1][0], patch[1][2]]  # up, down, left, right
        r = _laplacian(patch)[0][0]
        f.note((x + w / 2, y + w + 20), f"({' + '.join(map(_num, around))})", "ink")
        f.note((x + w / 2, y + w + 38), f"− 4 · {_num(patch[1][1])}", "ink")
        f.label((x + w / 2, y + w + 60), f"{words['response']} {_num(r)}", "orange" if r > 0 else "ink", upright=True)
    return f


# ---- the example: 25 pixels, 9 responses

def example_checker(p, lang="en"):
    """The checkerboard of the Example and its 3x3 responses, each drawn level with its pixel."""
    words = WORDS[lang]
    cell, gap, y = 38, 64, 28
    board = [[(i + j) % 2 for j in range(5)] for i in range(5)]
    f = canvas(5 * cell + gap + 3 * cell + 24, y + 5 * cell + 6)
    f.note((10 + 2.5 * cell, 13), words["image"], "gray")
    f.image(board, at=(10, y), cell=cell)
    f.polygon([(10 + a * cell, y + b * cell) for a, b in ((1, 1), (4, 1), (4, 4), (1, 4))], "purple", opacity=0, width=2.6)
    x = 10 + 5 * cell + gap
    f.arrow((x - gap + 14, y + 2.5 * cell), (x - 14, y + 2.5 * cell), "gray", width=1.6)
    f.note((x + 1.5 * cell, y + cell - 14), words["answers"], "gray")
    f.image(_laplacian(board), at=(x, y + cell), cell=cell, signed=True, full=4)
    return f

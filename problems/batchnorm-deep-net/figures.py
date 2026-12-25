"""The figures of batchnorm-deep-net (D-020, D-022). The problem has no variants: every function gets p = None.

Blue is what the layer takes its statistics from, orange the gradient that arrives, purple what the layer takes out
of it, green what comes out. In the last figure orange is the plain network and green the one with the layer.
"""
import math

from draw import canvas, grey, row

WORDS = {
    "en": {"picture": "picture", "channel": "channel", "stats": ["one mean,", "one standard", "deviation"],
           "arrives": "what arrives", "mean": "its mean", "along": r"its part along $\hat{x}$", "out": r"$dx$",
           "layer": "layer", "plain": "plain", "bn": "with batch normalisation"},
    "vi": {"picture": "ảnh", "channel": "kênh", "stats": ["một trung bình,", "một độ lệch", "chuẩn"],
           "arrives": "gradient đi tới", "mean": "trung bình của nó", "along": r"phần dọc theo $\hat{x}$", "out": r"$dx$",
           "layer": "lớp", "plain": "mạng thường", "bn": "có chuẩn hoá theo lô"},
}

# four small pictures, 7 x 7, and three kernels: their feature maps are what the first figure shows
PICTURES = [
    ["       ", "   #   ", "   #   ", " ##### ", "   #   ", "   #   ", "       "],
    ["       ", " #   # ", "  # #  ", "   #   ", "  # #  ", " #   # ", "       "],
    ["       ", " ##### ", "       ", "       ", "       ", " ##### ", "       "],
    ["       ", " ##### ", " #   # ", " #   # ", " #   # ", " ##### ", "       "],
]
KERNELS = [
    [[1, 1, 1], [1, 1, 1], [1, 1, 1]],
    [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]],
    [[-1, -1, -1], [0, 0, 0], [1, 1, 1]],
]


def _map(picture, kernel):
    ink = [[float(c == "#") for c in line] for line in picture]
    return [[sum(kernel[u][v] * ink[i + u][j + v] for u in range(3) for v in range(3)) for j in range(5)] for i in range(5)]


def one_channel(p, lang="en"):
    """A batch of four pictures with three channels each: the second channel, in all four, shares one mean and
    one standard deviation."""
    w = WORDS[lang]
    cell, step_x, step_y, left, top = 11, 82, 72, 82, 34
    size = 5 * cell
    f = canvas(left + 3 * step_x + size + 170, top + 2 * step_y + size + 14)
    for n, picture in enumerate(PICTURES):
        f.note((left + n * step_x + size / 2, 12), f"{w['picture']} {n + 1}")
        for c, kernel in enumerate(KERNELS):
            values = _map(picture, kernel)
            low, high = min(map(min, values)), max(map(max, values))
            x, y = left + n * step_x, top + c * step_y
            for i, line in enumerate(values):
                for j, v in enumerate(line):
                    f._rect(x + j * cell, y + i * cell, x + (j + 1) * cell, y + (i + 1) * cell, grey(v - low, high - low), 1)
            f._rect(x, y, x + size, y + size, "gray", 0, stroke="gray", width=1)
    for c in range(3):
        f.note((left - 18, top + c * step_y + size / 2), f"{w['channel']} {c + 1}", "blue" if c == 1 else "gray", anchor="end")
    x1, y0 = left + 3 * step_x + size + 8, top + step_y - 8
    f._rect(left - 8, y0, x1, y0 + size + 16, "blue", 0.12, stroke="blue", width=1.8)
    mid = y0 + size / 2 + 8
    f.arrow((x1 + 4, mid), (x1 + 36, mid), "blue")
    for k, line in enumerate(w["stats"]):
        f.note((x1 + 44, mid + 16 * (k - 1)), line, "blue", anchor="start")
    return f


X = [2, 4, 4, 4, 5, 5, 7, 9]  # the Example of the first step: mean 5, standard deviation 2, gamma 2, eps 0


def _stems(values, color):
    """Eight numbers as bars around a zero line, each with its value, and the inputs they belong to below."""
    bar, unit, zero = 20, 9, 92
    f = canvas(8 * bar + 4, 158)
    f._line((0, zero), (8 * bar + 4, zero), "gray", 1)
    for k, v in enumerate(values):
        x = 2 + k * bar
        if v:
            f._rect(x + 2, min(zero, zero - v * unit), x + bar - 2, max(zero, zero - v * unit), color, 0.55)
        f.note((x + bar / 2, zero - v * unit + (9 if v < 0 else -9)), f"${v:g}$", color if v else "gray")
        f.note((x + bar / 2, 148), f"${X[k]}$")
    return f


def taken_out(p, lang="en"):
    """The gradient of the Example at x: what arrives, less its mean, less its part along x-hat."""
    w = WORDS[lang]
    mean, sigma, gamma = 5, 2, 2
    x_hat = [(x - mean) / sigma for x in X]
    arrives = [gamma * dy / sigma for dy in (0, 0, 0, 0, 0, 0, 0, 8)]
    average = sum(arrives) / 8
    slope = sum(a * h for a, h in zip(arrives, x_hat)) / 8
    along = [slope * h for h in x_hat]
    dx = [a - average - b for a, b in zip(arrives, along)]
    return row(_stems(arrives, "orange"), _stems([average] * 8, "purple"), _stems(along, "purple"), _stems(dx, "green"),
               between=["−", "−", "="], captions=[w["arrives"], w["mean"], w["along"], w["out"]], gap=26)


LAYERS = [1, 5, 10, 15, 20]  # measured before the first training step
PLAIN = [0.23, 0.003, 0.00002, 2e-7, 2e-9]
NORMALISED = [0.55, 0.54, 0.50, 0.48, 0.50]


def spread(p, lang="en"):
    """How much a layer's output differs from picture to picture, layer by layer, on a logarithmic scale."""
    w = WORDS[lang]
    left, top, dx, dy = 58, 16, 22, 24
    at = lambda layer, value: (left + (layer - 1) * dx, top - math.log10(value) * dy)
    right, bottom = left + 19 * dx, top + 9 * dy
    f = canvas(right + 24, bottom + 44)
    for k in range(0, 10, 3):
        y = top + k * dy
        f._line((left - 8, y), (right + 8, y), "light", 1, layer=0)
        f.label((left - 14, y), "1" if k == 0 else f"10^{{-{k}}}", "gray", anchor="end")
    for layer in LAYERS:
        f.note((at(layer, 1)[0], bottom + 14), f"${layer}$")
    f.note(((left + right) / 2, bottom + 33), w["layer"])
    for values, color in ((PLAIN, "orange"), (NORMALISED, "green")):
        points = [at(layer, v) for layer, v in zip(LAYERS, values)]
        for a, b in zip(points, points[1:]):
            f.segment(a, b, color, width=2)
        for q in points:
            f.point(q, color=color, r=3.8)
    f.note(at(10, 0.5), w["bn"], "green", offset=(0, 17))
    f.note(at(10, 0.00002), w["plain"], "orange", offset=(12, -8), anchor="start")
    return f

"""Figures of a-few-layers-are-enough (D-020), and the numbers its pages show (`show`).

Two kinds of picture.

Tables of numbers as cells (`draw.matrix`). A patch of an image is drawn in greys, a larger number
brighter, with its numbers in ink: the greys are the data, so no role colour is used there. A table
with negative entries (what a layer leaves, a layer of a stack, a kernel) has light cells where the
entry is positive and darker cells where it is negative, as the patterns of where-the-camera-stands.
The four layers of checkpoint 3 are shaded by size as well, in one scale, so that a weak layer looks weak.
The two factors of a layer are tinted: the column blue, the row orange.

One plane (after checkpoint 2): the three columns of the patch as points, the top pixel along x and
the bottom pixel along y. The line of u_1 is blue, the shadows of the columns on it purple, and what
is left of each column green.

Briefs draw the givens only: the patch or the kernel as it stands. No layer, no factor of a layer
and no picture of fewer layers is drawn before its checkpoint is passed.

The fixed examples are no variant's: the patch of the overview has four columns (a variant's patch
of one layer has three), and the plus-shaped blur and its multiples are rejected in variants.py.
"""
import math
from fractions import Fraction

from draw import Plane, fit, grey, matrix, row, tick_step

LIGHT, STRIPES = [4, 2, 1], [5, 1, 3, 1]      # the overview's patch: light on three rows, four stripes
PLUS = [[0, 3, 0], [3, 3, 3], [0, 3, 0]]      # the plus-shaped blur: eigenvalues 6 and -3
BINOMIAL = [[1, 2, 1], [2, 4, 2], [1, 2, 1]]  # its first layer, 6 q q^T with q = (1, 2, 1) / sqrt(6)

WORDS = {
    "en": {"light": "the light", "stripes": "the stripes", "patch": "the patch",
           "your_patch": "your patch", "c": "$c$", "r": "$r^\\top$",
           "layer": "$A_1$, the first layer", "rest": "what it leaves, $A - A_1$",
           "top": "top pixel", "bottom": "bottom pixel",
           "layer_k": "layer {}: $\\sigma_{} = {}$",
           "one": "$A_1$: 1 layer", "more": "$A_{}$: {} layers",
           "k1": "$K_1$: the layer of ${}$", "k2": "the layer of ${}$", "kernel": "your kernel $K$",
           "binomial": "the layer of $6$", "minus": "the layer of $-3$", "plus": "the plus-shaped blur"},
    "vi": {"light": "ánh sáng", "stripes": "các sọc", "patch": "mảnh ảnh",
           "your_patch": "mảnh ảnh của bạn", "c": "$c$", "r": "$r^\\top$",
           "layer": "$A_1$, lớp thứ nhất", "rest": "phần nó bỏ lại, $A - A_1$",
           "top": "điểm ảnh trên", "bottom": "điểm ảnh dưới",
           "layer_k": "lớp {}: $\\sigma_{} = {}$",
           "one": "$A_1$: 1 lớp", "more": "$A_{}$: {} lớp",
           "k1": "$K_1$: lớp của ${}$", "k2": "lớp của ${}$", "kernel": "kernel $K$ của bạn",
           "binomial": "lớp của $6$", "minus": "lớp của $-3$", "plus": "kernel hình dấu cộng"},
}


def _w(lang):
    return WORDS.get(lang, WORDS["en"])


# ---- numbers (the same steps as the pages; nothing is read from ref.py)

def _outer(c, r, scale=1):
    return [[Fraction(x) * Fraction(y) * scale for y in r] for x in c]


def _minus(A, B):
    return [[Fraction(x) - Fraction(y) for x, y in zip(ra, rb)] for ra, rb in zip(A, B)]


def _stripes(p):
    """Checkpoint 1: the column c (top entry as the page fixes it) and the row r."""
    A, top = p["stripes"]["A"], p["stripes"]["top"]
    c = [top * A[i][0] // A[0][0] for i in range(3)]
    r = [v // top for v in A[0]]
    return A, c, r


def _photo(p):
    """Checkpoint 2: A A^T, its eigenvalues, the whole eigenvector (x, y) of the larger one, its
    squared length n, the first layer and what it leaves."""
    A = p["photo"]["A"]
    G = [[sum(a * b for a, b in zip(A[i], A[j])) for j in range(2)] for i in range(2)]
    root = math.isqrt((G[0][0] - G[1][1]) ** 2 + 4 * G[0][1] ** 2)
    lam1, lam2 = (G[0][0] + G[1][1] + root) // 2, (G[0][0] + G[1][1] - root) // 2
    x, y = G[0][1], lam1 - G[0][0]
    g = math.gcd(x, y)
    x, y = x // g, y // g
    n = x * x + y * y
    A1 = [[Fraction(u * (x * A[0][j] + y * A[1][j]), n) for j in range(3)] for u in (x, y)]
    return A, G, lam1, lam2, (x, y), n, A1, _minus(A, A1)


def _stack(p):
    """Checkpoint 3: the four layers sigma_i u_i v_i^T, the patch, and the pictures of 1, 2 and 3 layers."""
    s = p["stack"]
    sigma, U, V = s["sigma"], s["U"], s["V"]
    layers = [_outer([U[k][i] for k in range(4)], [V[k][i] for k in range(4)], Fraction(sigma[i], 4)) for i in range(4)]
    pictures = [[[sum(L[r][c] for L in layers[:k]) for c in range(4)] for r in range(4)] for k in (1, 2, 3, 4)]
    return sigma, U, V, layers, pictures


def _kernel(p):
    """Checkpoint 4: the eigenvalues of a and b, and the two layers, the one of larger size first:
    (eigenvalue, eigenvector, its squared length, its name on the page, the layer)."""
    k = p["kernel"]
    K = k["K"]
    out = []
    for name in ("a", "b"):
        v = k[name]
        Kv = [sum(K[i][j] * v[j] for j in range(3)) for i in range(3)]
        n = sum(x * x for x in v)
        lam = Fraction(sum(x * y for x, y in zip(Kv, v)), n)
        out.append({"lam": lam, "v": v, "n": n, "name": name, "Kv": Kv, "layer": _outer(v, v, lam / n)})
    out.sort(key=lambda t: -abs(t["lam"]))
    return K, out


# ---- writing numbers

def _frac(v) -> str:
    """A fraction as the pages show it in LaTeX: a whole number, or -\\tfrac{7}{5}."""
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ("-" if v < 0 else "") + rf"\tfrac{{{abs(v.numerator)}}}{{{v.denominator}}}"


def _fracs(M):
    return [[_frac(v) for v in r] for r in M]


def _cell(v):
    """An entry as a cell shows it: a whole number, a half as a decimal (2.5), another fraction on one line (7/5)."""
    v = Fraction(v)
    if v.denominator == 1:
        return int(v)
    if v.denominator == 2:
        return float(v)
    return f"{v.numerator}/{v.denominator}"


def _root(n: int) -> str:
    """The root of a whole number in LaTeX, with its square factor taken out: 14\\sqrt{2}."""
    k = max(d for d in range(1, math.isqrt(n) + 1) if n % (d * d) == 0)
    m = n // (k * k)
    return str(k) if m == 1 else (rf"{k}\sqrt{{{m}}}" if k > 1 else rf"\sqrt{{{m}}}")


# ---- cells

def _grey(values, size=46, full=None):
    """A patch of pixels: grey squares, a larger number brighter, with the numbers in ink."""
    full = full or max(float(v) for r in values for v in r)
    fills = {(i, j): grey(float(v), full) for i, r in enumerate(values) for j, v in enumerate(r)}
    return matrix([[_cell(v) for v in r] for r in values], cell=size, fills=fills, shade=1.0, brackets=False)


def _signed(values, size=46, full=None):
    """A table with negative entries: light cells where the entry is positive, darker where it is negative,
    a grey in between where it is 0. With `full`, the size of an entry counts too: `full` is the lightest
    cell, -`full` the darkest."""
    def shade(v):
        if full:
            return grey(float(v) + full, 2 * full)
        return "rgb(246,246,246)" if v > 0 else "rgb(176,176,176)" if v < 0 else "rgb(212,212,212)"
    fills = {(i, j): shade(v) for i, r in enumerate(values) for j, v in enumerate(r)}
    return matrix([[_cell(v) for v in r] for r in values], cell=size, fills=fills, shade=1.0, brackets=False)


def _factor(values, color, size=46):
    """A factor of a layer, a column or a row, tinted with its role colour."""
    fills = {(i, j): color for i, r in enumerate(values) for j, _ in enumerate(r)}
    return matrix([[_cell(v) for v in r] for r in values], cell=size, fills=fills)


def _wide(values, size=46):
    """A cell wide enough for the longest entry (a fraction on one line)."""
    longest = max(len(str(_cell(v))) for r in values for v in r)
    return (max(size, 9 * longest + 14), size)


# ---- the overview

def column_times_row(p, lang="en"):
    """The overview: a patch of three rows and four columns as a column times a row."""
    w = _w(lang)
    patch = [[x * y for y in STRIPES] for x in LIGHT]
    return row(_factor([[v] for v in LIGHT], "blue"), _factor([STRIPES], "orange"), _grey(patch),
               captions=[w["light"], w["stripes"], w["patch"]], between=["·", "="], gap=40)


# ---- checkpoint 1

def striped_patch(p, lang="en"):
    """Checkpoint 1's brief: the variant's patch (given)."""
    return _grey(p["stripes"]["A"], size=52)


def stripes_split(p, lang="en"):
    """After checkpoint 1: the column times the row is the patch."""
    w = _w(lang)
    A, c, r = _stripes(p)
    return row(_factor([[v] for v in c], "blue"), _factor([r], "orange"), _grey(A),
               captions=[w["c"], w["r"], w["your_patch"]], between=["·", "="], gap=40)


# ---- checkpoint 2

def photo_patch(p, lang="en"):
    """Checkpoint 2's brief: the variant's patch (given)."""
    return _grey(p["photo"]["A"], size=52)


def layer_and_rest(p, lang="en"):
    """After checkpoint 2: the first layer, plus what it leaves, is the patch."""
    w = _w(lang)
    A, G, lam1, lam2, xy, n, A1, rest = _photo(p)
    full = max(v for r in A for v in r)
    cell = max(_wide(A1), _wide(rest))
    return row(_grey(A1, cell, full), _signed(rest, cell), _grey(A, cell[1], full),
               captions=[w["layer"], w["rest"], w["your_patch"]], between=["+", "="], gap=40)


def columns_on_a_line(p, lang="en"):
    """After checkpoint 2: the columns of the patch as points of the plane, the line along u_1, the
    shadow of each column on it (a column of the first layer) and what is left of it."""
    w = _w(lang)
    A, G, lam1, lam2, (x, y), n, A1, rest = _photo(p)
    cols = [(A[0][j], A[1][j]) for j in range(3)]
    shadows = [(float(A1[0][j]), float(A1[1][j])) for j in range(3)]
    xr, yr, scale = fit(cols + shadows + [(0, 0)], 330, high=34, margin=1)
    f = Plane((-0.5, xr[1]), (-0.5, yr[1]), scale=scale)  # every column has positive entries: no tick at -1
    step = tick_step(scale)
    f.grid(step)
    f.axes(names=("", ""), ticks=step)
    f.line((0, 0), (x, y), "blue", width=1.8)
    line = f.visible((0, 0), (x, y))
    drawn = [line] + [(c, s) for c, s in zip(cols, shadows)] + list(cols) + list(shadows)
    for c, s in zip(cols, shadows):
        f.segment(c, s, "green", width=1.8)
        f.point(s, color="purple", hollow=True)
    for j, c in enumerate(cols):
        f.point(c)
        name = f"a_{j + 1}"
        f.label(c, name, **f.place(c, name, avoid=drawn))
    tip = line[1] if line[1][0] + line[1][1] > line[0][0] + line[0][1] else line[0]
    f.label(tip, "u_1", "blue", **f.place(tip, "u_1", avoid=drawn, dist=16))
    f.note((f.x1, 0), w["top"], offset=(-4, 26), anchor="end")
    f.note((0, f.y1), w["bottom"], offset=(8, 2), anchor="start")
    return f


# ---- checkpoint 3

def stored_patch(p, lang="en"):
    """Checkpoint 3's brief: the variant's patch (given: the sum of its four layers)."""
    return _grey(_stack(p)[4][3], size=44)


def four_layers(p, lang="en"):
    """After checkpoint 3: the four layers, the strongest first, shaded in one scale."""
    w = _w(lang)
    sigma, U, V, layers, pictures = _stack(p)
    full = max(abs(float(v)) for L in layers for r in L for v in r)
    return row(*[_signed(L, 40, full) for L in layers],
               captions=[w["layer_k"].format(k + 1, k + 1, sigma[k]) for k in range(4)], between="+", gap=20)


def closer_and_closer(p, lang="en"):
    """After checkpoint 3: the pictures of one, two and three layers, and the patch."""
    w = _w(lang)
    sigma, U, V, layers, pictures = _stack(p)
    full = max(v for r in pictures[3] for v in r)
    captions = [w["one"]] + [w["more"].format(k, k) for k in (2, 3)] + [w["your_patch"]]
    return row(*[_grey(P, 38, full) for P in pictures], captions=captions, gap=26)


# ---- checkpoint 4

def your_kernel(p, lang="en"):
    """Checkpoint 4's brief: the variant's kernel (given)."""
    return _signed(p["kernel"]["K"], size=50)


def kernel_layers(p, lang="en"):
    """After checkpoint 4: the two layers of the kernel, the one of larger size first."""
    w = _w(lang)
    K, (first, second) = _kernel(p)
    cell = max(_wide(first["layer"]), _wide(second["layer"]))
    return row(_signed(first["layer"], cell), _signed(second["layer"], cell), _signed(K, cell[1]),
               captions=[w["k1"].format(rf"\lambda = {_cell(first['lam'])}"), w["k2"].format(rf"\lambda = {_cell(second['lam'])}"),
                         w["kernel"]], between=["+", "="], gap=40)


def plus_blur(p, lang="en"):
    """After checkpoint 4: the plus-shaped blur as its two layers (fixed numbers, no variant's)."""
    w = _w(lang)
    rest = _minus(PLUS, BINOMIAL)
    return row(_signed(BINOMIAL), _signed(rest), _signed(PLUS),
               captions=[w["binomial"], w["minus"], w["plus"]], between=["+", "="], gap=40)


# ---- words and numbers the pages need that the variant does not hold (judge.py page_values)

def show(p, lang="en"):
    """What the pages write beside the variant's own numbers."""
    out = {}

    # checkpoint 1
    A, c, r = _stripes(p)
    cc, rr = sum(v * v for v in c), sum(v * v for v in r)
    out["one"] = {
        "c": c, "r": r, "corner": A[0][0], "first_col": [A[i][0] for i in range(3)], "first_row": A[0],
        "cc": cc, "rr": rr, "sigma": _root(cc * rr),
        "col_ratio": _frac(Fraction(r[1], r[0])),
    }

    # checkpoint 2
    A, G, lam1, lam2, (x, y), n, A1, rest = _photo(p)
    rows = [sum(v * v for v in row_) for row_ in A]
    colsq = [sum(A[i][j] ** 2 for i in range(2)) for j in range(3)]
    i0, j0 = rows.index(max(rows)), colsq.index(max(colsq))
    slip = [[Fraction(A[i][j0] * A[i0][j], A[i0][j0]) for j in range(3)] for i in range(2)]
    slip_err = sum(v * v for row_ in _minus(A, slip) for v in row_)
    out["two"] = {
        "G": G, "tr": G[0][0] + G[1][1], "det": G[0][0] * G[1][1] - G[0][1] ** 2,
        "lam1": lam1, "lam2": lam2, "x": x, "y": y, "n": n, "total": lam1 + lam2,
        "row": [x * A[0][j] + y * A[1][j] for j in range(3)], "A1": _fracs(A1),
        "kept": _frac(Fraction(lam1, lam1 + lam2)), "percent": round(100 * lam1 / (lam1 + lam2)),
        "kept_reduced": Fraction(lam1, lam1 + lam2).denominator != lam1 + lam2,
        "slip_row": i0 + 1, "slip_col": j0 + 1, "slip_err": _frac(slip_err),
        "slip_err_dec": f"{float(slip_err):.1f}", "slip_whole": Fraction(slip_err).denominator == 1,
    }

    # checkpoint 3
    sigma, U, V, layers, pictures = _stack(p)
    row_i, col_j = p["stack"]["at"]
    s2 = U[row_i - 1][1] * V[col_j - 1][1]
    sq = [s * s for s in sigma]
    out["three"] = {
        "u2": U[row_i - 1][1], "v2": V[col_j - 1][1], "sign2": "+" if s2 > 0 else "-",
        "pixel": _frac(pictures[1][row_i - 1][col_j - 1]),
        "whole": int(pictures[3][row_i - 1][col_j - 1]),
        "errs": [_root(sum(sq[k:])) for k in (1, 2, 3)],
        "decimals": [f"{math.sqrt(sum(sq[k:])):.1f}" for k in (1, 2, 3)],
        "rooted": [math.isqrt(sum(sq[k:])) ** 2 != sum(sq[k:]) for k in (1, 2, 3)],
        "added": sum(sigma[1:]),
        "keeps1": round(100 * sq[0] / sum(sq)), "keeps2": round(100 * (sq[0] + sq[1]) / sum(sq)),
    }

    # checkpoint 4
    K, (first, second) = _kernel(p)
    by_name = {t["name"]: t for t in (first, second)}
    out["four"] = {
        "Ka": by_name["a"]["Kv"], "Kb": by_name["b"]["Kv"],
        "la": _frac(by_name["a"]["lam"]), "lb": _frac(by_name["b"]["lam"]),
        "strong": first["name"],
        "lam1": _frac(first["lam"]), "lam2": _frac(second["lam"]),
        "size1": _frac(abs(first["lam"])), "size2": _frac(abs(second["lam"])),
        "n1": first["n"], "factor": _frac(first["lam"] / first["n"]), "K1": _fracs(first["layer"]),
    }
    return out

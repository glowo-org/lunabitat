"""For the direction that the matrix sends to zero, a direction that can be seen in the data: a
line that the points on the page lie along.

landings   the direction of the columns of H, the line on which all the outputs lie, written with
           w = 0, in the place of the direction that F cannot see. A basis vector with w = 1,
           where the basis has one, is kept.
sources    (x2 - x1, y2 - y1, 0), the direction in which the three source points follow each other.

The other two fields are right."""
from fractions import Fraction


def rref(rows):
    """The reduced row echelon form and its pivot columns: column by column from the left, the
    first entry that is not zero, at or below the current row, is exchanged up, scaled to 1, and
    clears the rest of its column. A column without such an entry gets no pivot."""
    R = [[Fraction(v) for v in row] for row in rows]
    m, n = len(R), len(R[0])
    pivots = []
    for c in range(n):
        r = len(pivots)
        if r == m:
            break
        i = next((i for i in range(r, m) if R[i][c] != 0), None)
        if i is None:
            continue
        R[r], R[i] = R[i], R[r]
        R[r] = [x / R[r][c] for x in R[r]]
        for i in range(m):
            if i != r:
                f = R[i][c]
                R[i] = [x - f * y for x, y in zip(R[i], R[r])]
        pivots.append(c)
    return R, pivots


def null_space(rows):
    """The special solutions: one for each free column, that unknown 1 and the other free ones 0;
    each pivot unknown is then minus the entry of its row in the free column."""
    R, pivots = rref(rows)
    n = len(R[0])
    basis = []
    for f in (c for c in range(n) if c not in pivots):
        x = [Fraction(0)] * n
        x[f] = Fraction(1)
        for r, c in enumerate(pivots):
            x[c] = -R[r][f]
        basis.append(x)
    return basis


def pinned(rows, right, pin):
    """The solution of a system whose unknown number `pin` is 0: any solution, minus the multiple
    of the null-space vector that brings that entry to zero. The matrix has one free column here."""
    n = len(rows[0])
    R, pivots = rref([list(row) + [b] for row, b in zip(rows, right)])
    assert n not in pivots, "the system has no solution"
    start = [Fraction(0)] * n                       # the free unknown 0, the pivot unknowns from R
    for r, c in enumerate(pivots):
        start[c] = R[r][n]
    (step,) = null_space(rows)
    return [x - start[pin] / step[pin] * y for x, y in zip(start, step)]


def landings(second):
    """F = [H | h] with H of rank 1. The null space of M = [H | h - P] comes from its reduced
    form: two free unknowns when the last column is a multiple of the others too, one when it is
    not. Every output is h plus a multiple of the first column of H (the second column is a
    multiple of the first), so the output line or column `at` is met for one multiple only. The
    sources of that point solve H z = w - h."""
    F = second["F"]
    H = [row[:2] for row in F]
    h = [row[2] for row in F]
    i = 0 if second["line"] == "column" else 1      # the coordinate of the output that is given
    multiple = Fraction(second["at"] - h[i], H[i][0])
    k = h[1 - i] + multiple * H[1 - i][0]
    w = [second["at"], k] if i == 0 else [k, second["at"]]
    pin = "xy".index(second["pin"])
    step = null_space(H)[0]
    # one solution of H z = w - h, then along the null space until the pinned coordinate is right
    start = pinned(H, [w[0] - h[0], w[1] - h[1]], pin)
    z = [x + second["pin_value"] / step[pin] * y for x, y in zip(start, step)]
    return {"kernel": null_space(second["M"]), "k": k, "one": z}


def sources(second):
    """K has the rows (x_i, y_i, 1) of three source points on one line: rank 2. Any solution of
    K r = x' gives the point Q, on the same line, the same x'."""
    K, xs = second["K"], second["xs"]
    r = pinned(K, xs, "ab".index(second["pin"]))
    k = sum(x * y for x, y in zip(r, second["Q"] + [1]))
    return {"kernel": null_space(K), "k": k, "one": r}


def right(p):
    return (landings if p["case"] == "landings" else sources)(p["second"])


def whole(v):
    """A vector of fractions with its denominators cleared, as a learner would write it."""
    den = 1
    for x in v:
        den = den * Fraction(x).denominator // gcd(den, Fraction(x).denominator)
    return [Fraction(x) * den for x in v]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def form(out):
    return {"kernel": [[float(v) for v in vec] for vec in out["kernel"]], "k": float(out["k"]),
            "one": [float(v) for v in out["one"]]}


def answer(p):
    out, second = right(p), p["second"]
    if p["case"] == "landings":
        H = second["H"]
        out["kernel"] = [vec if vec[2] != 0 else [H[0][0], H[1][0], 0] for vec in out["kernel"]]
    else:
        (x1, y1), (x2, y2) = second["src"][0], second["src"][1]
        out["kernel"] = [[x2 - x1, y2 - y1, 0]]
    return form(out)

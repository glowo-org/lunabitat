"""The right-hand side is used as it stands on the page, where it has to be changed first.

landings   H z = w is solved for the reached point w, the shift h not taken off: the equation of
           the coordinate that the page gives, with the pinned coordinate put in.
sources    K is eliminated, but the x' of the matches do not go through the row operations: the
           first two rows of U are solved with the first two x' as they were given.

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
        i = 0 if second["line"] == "column" else 1
        pin = "xy".index(second["pin"])
        z = [Fraction(0), Fraction(0)]
        z[pin] = Fraction(second["pin_value"])
        z[1 - pin] = (second["at"] - H[i][pin] * z[pin]) / H[i][1 - pin]
        out["one"] = z
    else:
        K, xs = [[Fraction(v) for v in row] for row in second["K"]], second["xs"]
        l21 = K[1][0] / K[0][0]
        row1, row2 = K[0], [v - l21 * t for v, t in zip(K[1], K[0])]
        z1, z2 = Fraction(xs[0]), Fraction(xs[1])          # z2 should be xs[1] - l21 * xs[0]
        if second["pin"] == "b":                           # b = 0: row 2 gives t_x, row 1 gives a
            t = z2 / row2[2]
            out["one"] = [(z1 - row1[2] * t) / row1[0], Fraction(0), t]
        else:                                              # a = 0: two equations for b and t_x
            det = row1[1] * row2[2] - row1[2] * row2[1]
            out["one"] = [Fraction(0), (z1 * row2[2] - row1[2] * z2) / det, (row1[1] * z2 - row2[1] * z1) / det]
    return form(out)

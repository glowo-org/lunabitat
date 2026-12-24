import numpy as np

W, H, PAD = 356, 264, 14   # the plot and the white border around it, in pixels
SHOWN = 1500               # at most this many samples are drawn
INK, GRID, FRAME = (60, 60, 60), (232, 234, 238), (150, 150, 150)


def _split(out, n, m):
    """The output as (R, values), or None when it does not have the right shape."""
    if out is None or np.shape(out) != (n * n + m,) or np.asarray(out).dtype.kind not in "biuf":
        return None
    out = np.asarray(out, dtype=np.float64)
    return out[: n * n].reshape(n, n), out[n * n :]


def _numbers(a, digits=5):
    with np.printoptions(precision=digits, suppress=False, linewidth=110, threshold=400):
        return np.array2string(np.asarray(a, dtype=np.float64) + 0.0)


class _Plot:
    """Pixel value from 0 to 1 to the right, exposure from `lo` to `hi` upwards."""

    def __init__(self, v, lo, hi):
        self.v, self.lo, self.hi = v, lo, hi
        self.pic = np.full((H + 2 * PAD, W + 2 * PAD, 3), 255, np.uint8)
        for a in (0.25, 0.5, 0.75):
            v.draw_line(self.pic, *self.at(a, lo), *self.at(a, hi), GRID)
        for b in np.arange(np.ceil(lo * 4) / 4, hi + 1e-9, 0.25):
            v.draw_line(self.pic, *self.at(0, b), *self.at(1, b), GRID)
        v.draw_polyline(self.pic, [self.at(0, lo), self.at(1, lo), self.at(1, hi), self.at(0, hi)], FRAME, closed=True)

    def at(self, x, y):
        y = min(max(float(y), self.lo - 9 * (self.hi - self.lo)), self.hi + 9 * (self.hi - self.lo))  # a wild curve leaves the plot, not the canvas
        return PAD + float(x) * W, PAD + (self.hi - y) / (self.hi - self.lo) * H

    def samples(self, x, y):
        step = max(1, len(x) // SHOWN)
        pts = [self.at(a, b) for a, b in zip(x[::step], y[::step])]
        self.v.draw_points(self.pic, pts, INK, r=1 if len(pts) > 60 else 3)
        return self

    def curve(self, query, values, color, width=2):
        order = np.argsort(query, kind="stable")
        pts = [self.at(a, b) for a, b in zip(query[order], values[order]) if np.isfinite(b)]
        if len(pts) > 12:
            self.v.draw_polyline(self.pic, pts, color, width=width)
        else:  # a few queries: marks, not a line through them
            self.v.draw_points(self.pic, pts, color, r=5, cross=True, width=2)
        return self


def _difference(v, query, diff):
    """Yours minus the reference at the queries, magnified until the largest one fills the plot."""
    top = float(np.abs(diff).max())
    plot = _Plot(v, -1.0, 1.0)
    v.draw_line(plot.pic, *plot.at(0, 0), *plot.at(1, 0), FRAME)
    if top > 0:
        plot.curve(query, diff / top, v.RED)
    return plot.pic, top


def _q_error(x, R):
    """How far the columns of A R^-1 are from orthonormal: the largest entry of Q^T Q - I."""
    n = R.shape[0]
    A = np.vander(x, n, increasing=True)
    with np.errstate(all="ignore"):
        Q = np.empty_like(A)
        for j in range(n):
            Q[:, j] = (A[:, j] - Q[:, :j] @ R[:j, j]) / R[j, j]
        off = np.abs(Q.T @ Q - np.eye(n))
    return float(off.max()) if np.isfinite(off).all() else float("inf")


def _r_panels(v, R, title):
    n = R.shape[0]
    if n <= 4:
        return [v.text(_numbers(R), title)]
    return [v.text(_numbers(np.diag(R), 3), f"diagonal of {title}", f"R has shape ({n}, {n})")]


def render(args, expected, got, v):
    """The samples as dots and the fitted curve at the queries: the reference in green, a submission
    in blue over it. A wrong curve is usually wrong by less than a pixel, so the difference is drawn
    again, magnified, with the two numbers the judge looks at."""
    x, y = np.asarray(args["x"], np.float64), np.asarray(args["y"], np.float64)
    query = np.asarray(args["query"], np.float64)
    n, m = int(args["degree"]) + 1, len(query)
    want = _split(expected, n, m)
    lo = min(0.0, float(y.min()), float(want[1].min()) if want else 0.0) - 0.02
    hi = max(1.0, float(y.max()), float(want[1].max()) if want else 1.0) + 0.02

    caption = (f"{len(x)} samples, degree {n - 1}, {m} quer{'y' if m == 1 else 'ies'}; x from 0 to 1 to the right, "
               f"y from {lo:.2f} to {hi:.2f} upwards, a grid line every 0.25")
    if len(x) > SHOWN:
        caption += f"; every {max(1, len(x) // SHOWN)}th sample drawn"
    inputs = [v.image(_Plot(v, lo, hi).samples(x, y).pic, "samples: exposure y against pixel value x", caption)]
    if len(x) <= 12:
        inputs += [v.text(_numbers(x), "x"), v.text(_numbers(y), "y"), v.text(_numbers(query), "query")]
    rows = [{"label": "Input", "panels": inputs}]

    if want is not None:
        R, values = want
        pic = _Plot(v, lo, hi).samples(x, y).curve(query, values, v.GREEN).pic
        panels = [v.image(pic, "the fitted curve at the queries")] + _r_panels(v, R, "R")
        if m <= 12:
            panels.append(v.text(_numbers(values, 8), "values"))
        rows.append({"label": "Reference", "panels": panels})

    if got is not None:
        mine = _split(got, n, m)
        if mine is None:
            text = f"an array of shape ({n * n + m},) was expected, yours has shape {np.shape(got)}"
            rows.append({"label": "Yours", "panels": [v.text(text, "Yours")]})
        elif not np.isfinite(np.asarray(got, dtype=np.float64)).all():
            rows.append({"label": "Yours", "panels": [v.text("the output holds NaN or infinity", "Yours")]})
        else:
            R, values = mine
            plot = _Plot(v, lo, hi).samples(x, y)
            if want is not None:
                plot.curve(query, want[1], v.GREEN, width=4)
            panels = [v.image(plot.curve(query, values, v.BLUE).pic, "your curve (blue) over the reference (green)")]
            notes = []
            if want is not None:
                pic, top = _difference(v, query, values - want[1])
                panels.append(v.image(pic, "yours minus the reference, magnified",
                                      f"the plot runs from -{top:.3g} to +{top:.3g}"))
                notes.append(f"largest |yours - reference| = {top:.3g}")
            if (np.diag(R) > 0).all():
                notes.append(f"largest |entry of Q^T Q - I|, Q = A R^-1: {_q_error(x, R):.3g}")
            else:
                notes.append("the diagonal of R is not positive")
            panels += _r_panels(v, R, "your R")
            panels.append(v.text("\n".join(notes), "check"))
            rows.append({"label": "Yours", "panels": panels})
    return rows

"""A test as a table: the numbers here are far too small for the default drawing, which rounds to 4 places."""
import numpy as np

ROWS = 12
LIMIT = 1e-10


def _table(names, columns):
    rows = [names] + [[f"{x:.12g}" if name != "relative error" else x for name, x in zip(names, r)] for r in zip(*columns)]
    widths = [max(len(r[i]) for r in rows) for i in range(len(names))]
    return "\n".join("  ".join(cell.rjust(w) for cell, w in zip(r, widths)) for r in rows)


def render(args, expected, got, v):
    u = args["u"]
    names, columns, order = ["u"], [u], np.arange(u.size)
    compare = got is not None and np.shape(got) == np.shape(expected)
    if compare:
        got = np.asarray(got, dtype=np.float64)
        with np.errstate(all="ignore"):
            off = np.where(got == expected, 0.0, np.abs(got - expected) / np.abs(expected))
        order = np.argsort(-np.nan_to_num(off, nan=np.inf), kind="stable")  # the worst first
    order = order[:ROWS]
    names.append("expected")
    columns = [u[order], expected[order]]
    if compare:
        names += ["yours", "relative error"]
        columns += [got[order], [f"{x:.1e}" + ("" if x <= LIMIT else "  <--") for x in off[order]]]
    shown = "" if u.size <= ROWS else f"{'the worst' if compare else 'the first'} {ROWS} of {u.size} values"
    return [{"label": None, "panels": [v.text(_table(names, columns), "Values", caption=shown or None)]}]

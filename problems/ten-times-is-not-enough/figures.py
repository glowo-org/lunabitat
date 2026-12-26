"""The figures of ten-times-is-not-enough (D-020). The problem has no variants: every function gets p = None.

One look for one role on every page, and in the drawing of the learner's map (visual.py): the strong pixel is
black, blue is kept by a forward sweep, orange by a backward sweep, red is lost. On the overview, where no
sweep has been named yet, green is a weak pixel that is kept. A number is the sweep that keeps the pixel, a
letter only says which pixel comes first. The sweeps are run by the second checker's own function."""
import importlib.util
from pathlib import Path

from draw import canvas, row

SIDE = 2  # room around a map for its outer line

# The words drawn inside the figures, by the page's language (D-021).
WORDS = {
    "en": {"before": "strong, weak and nothing", "after": "what must be kept",
           "with": "the chain runs down: all kept", "against": "the chain runs up: three lost",
           "still": "asked later", "already": "asked before",
           "columns": "up and down in columns", "teeth": "four rows of teeth"},
    "vi": {"before": "mạnh, yếu và không có gì", "after": "những gì phải được giữ",
           "with": "chuỗi đi xuống: giữ được hết", "against": "chuỗi đi lên: mất ba điểm",
           "still": "hỏi sau", "already": "đã hỏi trước",
           "columns": "lên và xuống theo cột", "teeth": "bốn hàng răng cưa"},
}

# An edge of a photo after the two thresholds: clear at the left, then faint, and some noise.
PHOTO = ["..............",
         "##............",
         "..#o.......o..",
         "....oo........",
         "......#.......",
         ".......#oo....",
         "..o.......oo..",
         "..oo.......o..",
         ".............."]
DOWN = [".......", ".#o....", "...o...", "...o...", "....o..", "......."]  # the sweep follows this chain
TWO = ["." * 12, "..o.........", "...o........", "...o........", "....o#......"] + ["." * 12] * 7  # the Example of the second step
COLUMNS = ["ooo.ooo.ooo."] + ["o.o.o.o.o.o."] * 10 + ["#.ooo.ooo.oo"]
TEETH = ["............", "o.o.o.o.o.o.", ".o.o.o.o.o.o", "...........o", ".o.o.o.o.o.o", "o.o.o.o.o.o.",
         "o...........", "o.o.o.o.o.o.", ".o.o.o.o.o.o", "...........o", ".o.o.o.o.o.o", "#.o.o.o.o.o."]


def _sweep_of(rows):
    """{pixel: the sweep that keeps it}, 0 for a strong one, from the checker of the second step."""
    path = Path(__file__).with_name("checkpoints") / "02-there-and-back" / "check.py"
    spec = importlib.util.spec_from_file_location("ten_times_check", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.sweep_of(rows)


def _map(rows, cell=24, fills=None, numbers=None, crossed=()):
    """A map as cells: black where it is strong, `fills` {pixel: colour} and `numbers` {pixel: number or letter} for the
    weak pixels, a gray ring for a weak pixel without a colour, a cross on the `crossed` ones."""
    h, w = len(rows), len(rows[0])
    f = canvas(w * cell + 2 * SIDE, h * cell + 2 * SIDE)
    values = [[str((numbers or {}).get((y, x), "")) for x in range(w)] for y in range(h)]
    f.matrix(values, at=(SIDE, SIDE), cell=cell, brackets=False, fills=fills, shade=0.32,
             strong=[at for at, c in (fills or {}).items() if c == "red"])  # an outline sets red off from orange
    f.polygon([(SIDE, SIDE), (SIDE + w * cell, SIDE), (SIDE + w * cell, SIDE + h * cell), (SIDE, SIDE + h * cell)], "gray", opacity=0, width=1)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            x0, y0 = SIDE + x * cell, SIDE + y * cell
            cx, cy = x0 + cell / 2, y0 + cell / 2
            if c == "#":
                f.polygon([(x0, y0), (x0 + cell, y0), (x0 + cell, y0 + cell), (x0, y0 + cell)], "ink", opacity=0.9, stroke=False)
            elif c == "o" and (y, x) not in (fills or {}):
                f.point((cx, cy), color="gray", r=cell * 0.17, hollow=True)
            if (y, x) in crossed:
                d = cell * 0.2
                f.segment((cx - d, cy - d), (cx + d, cy + d), "ink", width=1.6)
                f.segment((cx - d, cy + d), (cx + d, cy - d), "ink", width=1.6)
    return f


def _swept(rows, cell=24, last=None):
    """A map with the sweep of each kept pixel, in the colour of its way; red after the sweep `last`."""
    n = {at: k for at, k in _sweep_of(rows).items() if k}
    return _map(rows, cell, {at: "red" if last and k > last else "blue" if k % 2 else "orange" for at, k in n.items()}, n)


def two_thresholds(p, lang="en"):
    """A piece of a photo after the two thresholds, and what the last step of Canny keeps of it."""
    w, joined = WORDS.get(lang, WORDS["en"]), _sweep_of(PHOTO)
    kept = ["".join(c if (y, x) in joined else "." for x, c in enumerate(r)) for y, r in enumerate(PHOTO)]
    return row(_map(PHOTO, 20), _map(kept, 20, {at: "green" for at, k in joined.items() if k}),
               captions=[w["before"], w["after"]], between="→", gap=40)


def one_sweep(p):
    """The way of the sweep over a short chain, and the order in which it keeps the pixels."""
    cell, chain = 40, [at for at, k in sorted(_sweep_of(DOWN).items()) if k]
    f = _map(DOWN, cell, {at: "blue" for at in chain}, dict(zip(chain, "abcdefgh")))
    for y, r in enumerate(DOWN):  # an arrow through the middle of each row, open where a pixel stands
        at, x = SIDE + (y + 0.5) * cell, 0
        for piece in r.replace("#", "o").split("o"):
            if piece:
                ends = (SIDE + x * cell + 7, at), (SIDE + (x + len(piece)) * cell - 7, at)
                (f.arrow if x + len(piece) == len(r) else f.segment)(*ends, "gray", width=1.2)
            x += len(piece) + 1
    return f


def with_and_against(p, lang="en"):
    """The chain of the brief, and the same chain turned by half a turn: one sweep over each."""
    w, up = WORDS.get(lang, WORDS["en"]), [r[::-1] for r in DOWN[::-1]]
    panels = []
    for m in (DOWN, up):
        n = {at: k for at, k in _sweep_of(m).items() if k}
        panels.append(_map(m, 30, {at: "blue" if k == 1 else "red" for at, k in n.items()}, crossed=[at for at, k in n.items() if k > 1]))
    return row(*panels, captions=[w["with"], w["against"]], gap=44)


def eight_neighbours(p, lang="en"):
    """One kept pixel in the middle: the neighbours that the sweep asks after it, and those it asked before."""
    w, cell, side = WORDS.get(lang, WORDS["en"]), 46, 120
    f = canvas(3 * cell + 2 * side, 3 * cell + 2 * SIDE)
    f.matrix([[""] * 3 for _ in range(3)], at=(side, SIDE), cell=cell, brackets=False, shade=0.32, fills={(1, 1): "blue"})
    f.polygon([(side, SIDE), (side + 3 * cell, SIDE), (side + 3 * cell, SIDE + 3 * cell), (side, SIDE + 3 * cell)], "gray", opacity=0, width=1)
    cx, cy = side + 1.5 * cell, SIDE + 1.5 * cell
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if (dy, dx) != (0, 0):  # raster order: a neighbour comes later when it is lower, or further right in the row
                f.arrow((cx + dx * 0.58 * cell, cy + dy * 0.58 * cell), (cx + dx * 1.32 * cell, cy + dy * 1.32 * cell),
                        "blue" if (dy, dx) > (0, 0) else "red", width=2.2)
    f.note((side - 12, SIDE + cell / 2), w["already"], "red", anchor="end")
    f.note((side + 3 * cell + 12, SIDE + 2.5 * cell), w["still"], "blue", anchor="start")
    return f


def two_sweeps(p):
    """The Example of the second step: a map that needs 2 sweeps."""
    return _swept(TWO, 24)


def row_of_teeth(p):
    """One row of teeth, large: every sweep after the first keeps one pixel."""
    return _swept(TEETH[-2:], 44)


def long_and_toothed(p, lang="en"):
    """Four rows of teeth, and the longest chain in columns: what the program with 12 sweeps loses is red."""
    w = WORDS.get(lang, WORDS["en"])
    return row(_swept(TEETH, 24, 12), _swept(COLUMNS, 24, 12), captions=[w["teeth"], w["columns"]], gap=36)

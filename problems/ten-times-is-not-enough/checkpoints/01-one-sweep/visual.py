"""The learner's map: blue what the program keeps, red with a cross what it loses. solve() has no input, so
before a submission there is nothing to draw."""
import importlib.util
from pathlib import Path

import numpy as np

CELL = 32  # pixels on the screen; 12 cells are as wide as the web draws a picture
STRONG, KEPT, LOST = (31, 35, 40), (190, 212, 250), (235, 110, 110)
INK, LINE, WEAK = (31, 35, 40), (222, 225, 230), (150, 156, 165)


def _own(name):
    """A file of this folder as a module: the map is read and swept by the checker's own functions."""
    spec = importlib.util.spec_from_file_location(f"sweep_{name}", Path(__file__).with_name(f"{name}.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def draw(rows, kept, joined):
    """`kept` are the pixels that the program keeps, `joined` those that it should keep."""
    pic = np.full((CELL * len(rows), CELL * len(rows[0]), 3), 255, np.uint8)
    dy, dx = np.abs(np.mgrid[:CELL, :CELL] - (CELL - 1) / 2)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            cell = pic[y * CELL : (y + 1) * CELL, x * CELL : (x + 1) * CELL]
            if c == "#":
                cell[:] = STRONG
            elif (y, x) in kept:
                cell[:] = KEPT
            elif (y, x) in joined:
                cell[:] = LOST
                cell[(np.abs(dy - dx) < 1.5) & (dy < 8)] = INK
            elif c == "o":  # not joined to the strong one: a small ring
                cell[np.abs(np.hypot(dy, dx) - 6) < 1.2] = WEAK
            cell[0], cell[:, 0] = LINE, LINE
    return pic


def render(args, expected, got, v):
    if got is None:
        return [{"label": None, "panels": [v.text("solve() has no arguments.", "Input", "The result page draws your own map.")]}]
    c = _own("check")
    rows, why = c.read(got)
    if why:
        if got.ndim != 1 or got.dtype.kind != "U":
            return [{"label": None, "panels": [v.text(got, "Your answer")]}]
        shown = "\n".join(f"{y:>2}  {r[:40]}" for y, r in enumerate(got[:14]))
        return [{"label": None, "panels": [v.text(shown, "Your answer", "On the left, the number of each row.")]}]
    kept, joined = c.keep(rows), c.right(rows)
    lost = len(joined - kept)
    caption = ("Black: the strong pixel. Blue: the weak pixels that the program keeps. A ring: not joined to the strong pixel."
               + (f" Red: {lost} pixel{'s' * (lost != 1)} that the program loses." if lost else ""))
    return [{"label": None, "panels": [{"title": "Your map", "image": draw(rows, kept, joined), "text": "\n".join(rows), "caption": caption}]}]

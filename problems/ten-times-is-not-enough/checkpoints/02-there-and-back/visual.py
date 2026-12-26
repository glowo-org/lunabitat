"""The learner's map, each kept pixel with the number of its sweep: blue by a forward sweep, orange by a
backward sweep, red after the program has stopped. solve() has no input, so before a submission there is nothing to draw."""
import importlib.util
from pathlib import Path

import numpy as np

CELL = 32  # pixels on the screen; 12 cells are as wide as the web draws a picture
STRONG, FORWARD, BACKWARD, LOST = (31, 35, 40), (190, 212, 250), (252, 206, 170), (235, 110, 110)
INK, LINE, WEAK = (31, 35, 40), (222, 225, 230), (150, 156, 165)
DIGITS = ("111101101101111", "010110010010111", "111001111100111", "111001111001111", "101101111001001",
          "111100111001111", "111100111101111", "111001001010010", "111101111101111", "111101111001111")  # 3 x 5 each


def _own(name):
    """A file of this folder as a module: the map is read and swept by the checker's own functions."""
    spec = importlib.util.spec_from_file_location(f"sweeps_{name}", Path(__file__).with_name(f"{name}.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _number(cell, n, colour, k=3):
    """The number n in the middle of a cell, k screen pixels for each dot of a digit."""
    dots = np.hstack([np.pad(np.array(list(DIGITS[int(d)]), int).reshape(5, 3), ((0, 0), (0, 1))) for d in str(n)])[:, :-1]
    dots = dots.repeat(k, 0).repeat(k, 1).astype(bool)
    y, x = (CELL - dots.shape[0]) // 2, (CELL - dots.shape[1]) // 2
    cell[y : y + dots.shape[0], x : x + dots.shape[1]][dots] = colour


def draw(rows, kept, last):
    """`kept` is {pixel: its sweep}; a pixel with a sweep after `last` is lost."""
    pic = np.full((CELL * len(rows), CELL * len(rows[0]), 3), 255, np.uint8)
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            cell, n = pic[y * CELL : (y + 1) * CELL, x * CELL : (x + 1) * CELL], kept.get((y, x))
            if c == "#":
                cell[:] = STRONG
            elif n:
                cell[:] = LOST if n > last else FORWARD if n % 2 else BACKWARD
                _number(cell, n, INK)
            elif c == "o":  # not joined to the strong one: a small ring
                d = np.hypot(*(np.mgrid[:CELL, :CELL] - (CELL - 1) / 2))
                cell[np.abs(d - 6) < 1.2] = WEAK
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
    kept = c.sweep_of(rows)
    needs = max(kept.values())
    late = sum(n > c.SWEEPS for n in kept.values())
    caption = ("Black: the strong pixel. The numbers: the sweep that keeps the pixel, a forward one in blue, "
               "a backward one in orange. A ring: not joined to the strong pixel.") + (f" Red: {late} pixel{'s' * (late != 1)} that the program loses, because it stops after sweep {c.SWEEPS}." if late else "")
    return [{"label": None, "panels": [{"title": f"Your map needs {needs} sweep{'s' * (needs != 1)}", "image": draw(rows, kept, c.SWEEPS),
                                       "text": "\n".join(rows), "caption": caption}]}]

"""The answer is a map, and it is right when the program on the page (program.py) loses a pixel of it.

The reading of a map stands in the check.py of both checkpoints, because the judge's cache follows only
the files of a checkpoint's own folder. Change it in both: selfcheck.py compares them."""
import importlib.util
from pathlib import Path

SIDE = 12
MOST_WEAK = 8
PIXELS = [(y, x) for y in range(SIDE) for x in range(SIDE)]  # row by row, each row from left to right


def _program():
    """The program on the page: program.py beside this file, word for word what the learner reads."""
    spec = importlib.util.spec_from_file_location("one_sweep_program", Path(__file__).with_name("program.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


keep = _program().keep


def read(got):
    """The rows of the map as strings, or the first rule of the page that the answer breaks: (rows, None) or (None, why)."""
    if got.dtype.kind == "S":
        return None, 'got bytes; write the rows as "…", without the b in front'
    if got.dtype.kind != "U" and got.size:  # an empty list has no type of its own
        return None, f"return a list of {SIDE} strings, one for each row of the map; got values of type {got.dtype}"
    if got.ndim == 0:
        return None, f"return a list of {SIDE} strings, one for each row of the map; got a single string"
    if got.ndim > 1:
        return None, (f"return a list of {SIDE} strings, one for each row of the map; got an array of shape {got.shape}. "
                      'If each row is a list of characters, "".join(row) makes it a string')
    if len(got) != SIDE:
        return None, f"the map has {len(got)} row{'s' * (len(got) != 1)}; it must have {SIDE}"
    rows = [str(r) for r in got]
    for y, r in enumerate(rows):
        if len(r) != SIDE:
            shown = repr(r if len(r) <= 40 else r[:40] + "…")  # repr: a tab or the end of a line can be read
            return None, f'row {y} (the top row is row 0) has {len(r)} character{"s" * (len(r) != 1)}; it must have {SIDE}: {shown}'
        if odd := set(r) - set("#o."):
            return None, f'row {y} (the top row is row 0) has the character {min(odd)!r}; only "#", "o" and "." are allowed: {r!r}'
    strong = sum(r.count("#") for r in rows)
    if strong != 1:
        return None, f'the map has {strong or "no"} strong pixel{"s" * (strong > 1)}; it must have exactly one "#"'
    return rows, None


def right(m):
    """What must be kept: the strong pixel and all that a chain of weak pixels joins to it."""
    kept, todo = set(), [(y, x) for y, x in PIXELS if m[y][x] == "#"]
    while todo:
        y, x = todo.pop()
        if (y, x) not in kept and 0 <= y < SIDE and 0 <= x < SIDE and m[y][x] != ".":
            kept.add((y, x))
            todo += [(y + i, x + j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
    return kept


def check(expected, got, args):
    rows, why = read(got)
    if why:
        return False, why
    weak = sum(r.count("o") for r in rows)
    if weak > MOST_WEAK:
        return False, f'the map has {weak} weak pixels; at most {MOST_WEAK} "o" are allowed'
    joined = right(rows)
    if len(joined) == 1:
        return False, "No weak pixel of your map is joined to the strong one, so there is nothing here that the program could lose."
    if joined - keep(rows):
        return True, ""
    n = len(joined) - 1
    those = "the 1 weak pixel that is" if n == 1 else f"all {n} weak pixels that are"
    return False, f"The program is right on your map: it keeps {those} joined to the strong one. The drawing below shows them in blue."

"""The answer is a map. It is right when the program on the page (program.py) loses a pixel of it, and its score
is the number of sweeps it needs: forward, backward, forward, and so on, until every pixel that is joined to the
strong one is kept. The program stops after 12, so both say the same; if they ever do not, the error is ours.

The reading of a map stands in the check.py of both checkpoints, because the judge's cache follows only
the files of a checkpoint's own folder. Change it in both: selfcheck.py of the first one compares
them. visual.py and the figures of the pages use this file."""
import importlib.util
from pathlib import Path

SIDE = 12
SWEEPS = 12  # the program on the page: six times forward and backward


def _program():
    """The program on the page: program.py beside this file, word for word what the learner reads."""
    spec = importlib.util.spec_from_file_location("twelve_sweeps_program", Path(__file__).with_name("program.py"))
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


def near(kept, y, x):
    """Is one of the 8 neighbours kept?"""
    return any((y + i, x + j) in kept for i in (-1, 0, 1) for j in (-1, 0, 1))


def sweep_of(m):
    """{pixel: the sweep that keeps it} for all pixels that are ever kept, 0 for the strong one."""
    kept = {(y, x): 0 for y in range(len(m)) for x in range(len(m[y])) if m[y][x] == "#"}
    weak = [(y, x) for y in range(len(m)) for x in range(len(m[y])) if m[y][x] == "o"]
    n, last = 0, 0
    while n == last:  # until a whole sweep keeps nothing new
        n += 1
        for y, x in weak if n % 2 else weak[::-1]:
            if (y, x) not in kept and near(kept, y, x):
                kept[y, x] = last = n
    return kept


def check(expected, got, args):
    rows, why = read(got)
    if why:
        return False, why
    kept = sweep_of(rows)
    needs, n = max(kept.values()), len(kept) - 1
    broken = bool(set(kept) - keep(rows))
    if broken != (needs > SWEEPS):
        raise RuntimeError(f"program.py and sweep_of disagree on a map that needs {needs} sweeps: {rows}")
    score = {"value": needs, "unit": "sweeps", "better": "higher", "pass": SWEEPS + 1}
    if broken:
        return True, "", score
    if not n:
        return False, "No weak pixel of your map is joined to the strong one, so there is nothing here that the program could lose.", score
    those = "the 1 weak pixel that is" if n == 1 else f"all {n} weak pixels that are"
    return False, (f"Your map needs {needs} sweep{'s' * (needs != 1)}, and the program makes {SWEEPS}. "
                   f"So it keeps {those} joined to the strong one. The drawing below shows in which sweep each pixel is kept."), score

"""What the pages of the second step claim and no test sees, run by verify: the program is right on the author's
10,000 random maps, half of them need 2 sweeps or fewer, and program.py and sweep_of() always agree."""
import importlib.util
import random
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
SEED, MAPS = 0, 10_000  # the author's random maps


def _load(file):
    spec = importlib.util.spec_from_file_location(f"ten_times_self_{file.parent.name[:2]}_{file.stem}", file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def random_maps():
    """One strong pixel each, and anything from a few weak pixels to more than half of the map."""
    rng = random.Random(SEED)
    for _ in range(MAPS):
        share = rng.uniform(0.1, 0.6)
        cells = ["o" if rng.random() < share else "." for _ in range(144)]
        cells[rng.randrange(144)] = "#"
        yield ["".join(cells[12 * y : 12 * y + 12]) for y in range(12)]


def errors():
    check, program = _load(HERE / "check.py"), _load(HERE / "program.py")
    out, needs = [], []

    def compare(m, name):
        sweep = check.sweep_of(m)
        kept = program.keep(m)
        if kept != {at for at, k in sweep.items() if k <= check.SWEEPS}:
            out.append(f"program.py and sweep_of() disagree on {name}: {m}")
        return max(sweep.values()), kept == set(sweep)

    for file in [HERE / "ref.py", *sorted((HERE / "wrong").glob("*.py"))]:
        rows, why = check.read(np.asarray(_load(file).solve()))
        if not why:
            compare(rows, file.name)

    # The program looks at all 9 pixels around a place with a slow any(). For the 10,000 maps it gets a faster
    # near(), after a proof that the two are the same: both only ask whether one of some places is kept, so it
    # is enough to compare them with one kept pixel at a time.
    around = {(y, x): frozenset((y + i, x + j) for i in (-1, 0, 1) for j in (-1, 0, 1)) for y, x in program.PIXELS}
    slow, fast = program.near, lambda kept, y, x: not kept.isdisjoint(around[y, x])
    if any(slow({at}, *p) != fast({at}, *p) for at in program.PIXELS for p in program.PIXELS):
        return out + ["the faster near() of selfcheck.py is not the one of program.py"]
    program.near = fast
    for i, m in enumerate(random_maps()):
        n, right = compare(m, f"random map {i}")
        needs.append(n)
        if not right:
            out.append(f"the program is wrong on random map {i}, which needs {n} sweeps: {m}")
    if sorted(needs)[MAPS // 2 - 1] > 2:
        out.append("fewer than half of the random maps need 2 sweeps or fewer")
    return out[:3]

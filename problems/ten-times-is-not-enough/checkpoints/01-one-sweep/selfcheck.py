"""What the page of the first step rests on and no test sees, run by verify."""
import importlib.util
import inspect
import random
from pathlib import Path

HERE = Path(__file__).parent


def _load(file):
    spec = importlib.util.spec_from_file_location(f"ten_times_self_{file.parent.name[:2]}_{file.stem}", file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def errors():
    first, second = _load(HERE / "check.py"), _load(HERE.parent / "02-there-and-back" / "check.py")
    out = [] if inspect.getsource(first.read) == inspect.getsource(second.read) else ["read() differs in the check.py of the two steps"]
    rng = random.Random(1)
    for _ in range(400):
        share = rng.uniform(0.03, 0.6)
        cells = ["o" if rng.random() < share else "." for _ in range(144)]
        cells[rng.randrange(144)] = "#"
        m = ["".join(cells[12 * y : 12 * y + 12]) for y in range(12)]
        sweep = second.sweep_of(m)
        if first.right(m) != set(sweep):
            out.append(f"right() and sweep_of() disagree on what must be kept: {m}")
        if first.keep(m) != {at for at, k in sweep.items() if k <= 1}:
            out.append(f"program.py does not keep what the first sweep of sweep_of() keeps: {m}")
    return out[:3]

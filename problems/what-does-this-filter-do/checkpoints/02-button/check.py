"""How many of the hidden filters were found: every weight within 0.02. The first one that was not is shown."""
import numpy as np

NEAR = 0.02


def _rows(k):
    return "\n".join("  " + "  ".join(f"{v:7.3f}" for v in row) for row in k)


def check(expected, got, args):
    hidden = args["_weights"]
    score = {"correct": 0, "total": len(hidden), "need": 1.0}
    if got.shape != hidden.shape:
        return False, f"solve returned an array of shape {got.shape[1:]}, not (3, 3)", score
    if got.dtype.kind not in "iuf":
        return False, "solve must return an array of real numbers", score
    found = (np.abs(got - hidden) <= NEAR + 1e-9).all(axis=(1, 2))  # 1e-9: exactly 0.02 is within; NaN is not
    score["correct"] = int(found.sum())
    if found.all():
        return True, "", score
    g = int(np.argmin(found))
    return False, f"Filter {g + 1} of this test was not found. Its weights:\n{_rows(hidden[g])}\nYour answer:\n{_rows(got[g])}", score

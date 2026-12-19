import numpy as np


def solve(pages):
    """Any ink, in at least 4 rows: two specks at nearly the same height are as tall."""
    out = []
    for img in pages:
        rows = np.concatenate([[0], (img < 0.5).any(axis=1).astype(int), [0]])
        step = np.diff(rows)
        out.append(int((np.nonzero(step == -1)[0] - np.nonzero(step == 1)[0] >= 4).sum()))
    return np.array(out)

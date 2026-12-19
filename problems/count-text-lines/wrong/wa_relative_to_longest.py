import numpy as np


def solve(pages):
    """Bumps longer than a tenth of the longest bar: a line of one short word is shorter."""
    out = []
    for img in pages:
        ink = (img < 0.5).sum(axis=1)
        rows = np.concatenate([[0], (ink > 0.1 * ink.max()).astype(int), [0]])
        out.append(int((np.diff(rows) == 1).sum()))
    return np.array(out)

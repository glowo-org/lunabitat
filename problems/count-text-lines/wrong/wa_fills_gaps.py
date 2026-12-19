import numpy as np


def solve(pages):
    """Fills every gap under 9 rows before counting, to mend broken bumps: it joins close lines."""
    out = []
    for img in pages:
        rows = (img < 0.5).sum(axis=1) >= 5
        count, gap = 0, 9
        for r in rows:
            if r:
                count += gap >= 9
                gap = 0
            else:
                gap += 1
        out.append(count)
    return np.array(out)

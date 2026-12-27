"""What the page after this step says about the two bridges, held against every variant."""
from pathlib import Path

import templates

PROBLEM = Path(__file__).resolve().parents[2]


def errors():
    out = []
    for v in range(templates.count(PROBLEM)):
        p = templates.params(PROBLEM, v)
        crack, times = p["crack"], p["times"]
        cuts = [(sum(crack[k:]), crack[k:].count(0)) for k in range(len(crack))]
        lowest = lambda n: next(c for c in cuts if 3 * c[0] >= 2 * (c[0] + n * c[1]))  # the repair team's cut
        no_false = next(c for c in cuts if c[1] == 0)
        if lowest(times) != no_false:
            out.append(f"variant {v}: on the second bridge the repair team does not need the cut of the traffic office")
        if not lowest(1)[1]:
            out.append(f"variant {v}: C raises no false alarm, so its point does not drop")
        # "the second curve is much lower": at every cut with a false alarm, at most two thirds as high
        if any(w and 3 * t / (t + times * w) > 2 * t / (t + w) for t, w in cuts if t):
            out.append(f"variant {v}: a point of the second curve is not much lower")
    return out

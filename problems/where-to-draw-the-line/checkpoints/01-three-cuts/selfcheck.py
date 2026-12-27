"""What the pages of this step say about the strip, held against every variant."""
from pathlib import Path

import templates

PROBLEM = Path(__file__).resolve().parents[2]


def errors():
    out = []
    for v in range(templates.count(PROBLEM)):
        p = templates.params(PROBLEM, v)
        s, crack = p["scores"], p["crack"]
        n, total = len(s), sum(crack)
        cuts = [(sum(crack[k:]), crack[k:].count(0), k) for k in range(n + 1)]  # cracks found, false alarms
        # "only one pair of neighbouring photos is correct": each wish, read word for word, has one best cut
        wishes = [([c for c in cuts if c[0] == total], lambda c: -c[1]),
                  ([c for c in cuts if c[1] == 0], lambda c: c[0]),
                  ([c for c in cuts if c[0] + c[1] and 3 * c[0] >= 2 * (c[0] + c[1])], lambda c: c[0])]
        best = [[c for c in fit if value(c) == max(map(value, fit))] for fit, value in wishes]
        if [len(b) for b in best] != [1, 1, 1] or any(not 0 < b[0][2] < n for b in best):
            out.append(f"variant {v}: a wish does not name one pair of neighbouring photos")
            continue
        (a,), (b,), (c,) = best
        if not a[2] < c[2] < b[2]:
            out.append(f"variant {v}: on the way down, the cuts do not come in the order B, C, A")
        if not any(3 * t < 2 * (t + w) for t, w, k in cuts if c[2] < k < b[2]):
            out.append(f"variant {v}: the share of right alarms does not fall below two of three before C")
        if len(set(s)) < n or min(y - x for x, y in zip(s, s[1:])) < 5:
            out.append(f"variant {v}: two photos are too close for a cut between them")
    return out

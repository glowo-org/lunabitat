"""What the page after this step says about the two walks, held against every variant."""
from pathlib import Path

import templates

PROBLEM = Path(__file__).resolve().parents[2]


def errors():
    out = []
    for v in range(templates.count(PROBLEM)):
        val = templates.params(PROBLEM, v)["valley"]
        k, steep = val["k"], val["k"].index(max(val["k"]))
        for rate, falls in ((val["rate"], True), (val["larger"], False)):
            w = [val["start"]]
            for _ in range(4):
                w.append([x - rate * 2 * a * x for x, a in zip(w[-1], k)])
            loss = [sum(a * x * x for x, a in zip(q, k)) for q in w]
            if any((b < a) != falls for a, b in zip(loss, loss[1:])):
                out.append(f"variant {v}: with the rate {rate}, the loss does not {'fall' if falls else 'climb'} at every step")
            if any(a[steep] * b[steep] >= 0 or a[1 - steep] * b[1 - steep] <= 0 for a, b in zip(w, w[1:])):
                out.append(f"variant {v}: with the rate {rate}, the walk is no zigzag")
            if any((abs(b[steep]) < abs(a[steep])) != falls for a, b in zip(w, w[1:])):
                out.append(f"variant {v}: with the rate {rate}, the jumps do not get {'shorter' if falls else 'longer'}")
        if max(k) < 5 * min(k):
            out.append(f"variant {v}: the valley is not narrow")
    return out

"""What the pages of the first two steps say about the map, held against every variant."""
import importlib.util
import math
from pathlib import Path

import templates

PROBLEM = Path(__file__).resolve().parents[2]


def errors():
    spec = importlib.util.spec_from_file_location("down_figures", PROBLEM / "figures.py")
    figures = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(figures)
    out = []
    for v in range(templates.count(PROBLEM)):
        p = templates.params(PROBLEM, v)

        def height(q):
            return sum(g * (x - c) for g, x, c in zip(figures._slope(p, q), q, p["centre"])) / 2 / p["gap"]  # 1 from line to line

        if any(abs(height(q) - round(height(q))) > 1e-3 for q in p["places"]):
            out.append(f"variant {v}: a point of step 1 does not stand on a level line")
        steps, lands = [], []
        for q, across in zip(p["starts"], p["across"]):
            way, slope = figures._down(p, q)
            ends = [height([x + s * across / 2 * w for x, w in zip(q, way)]) for s in (-1, 1)]
            if any(abs(h - round(h)) > 2e-3 for h in ends) or round(ends[0]) - round(ends[1]) != 1:
                out.append(f"variant {v}: the gap around a start does not reach from one line to the next")
            if abs(slope * across - p["gap"]) > 2e-3:
                out.append(f"variant {v}: gap divided by distance is not the slope")
            steps.append(slope * p["rate"])
            lands.append([x + steps[-1] * w for x, w in zip(q, way)])
        far = [math.dist(q, p["centre"]) for q in p["starts"]]
        if far[steps.index(min(steps))] < far[steps.index(max(steps))] + 0.5:
            out.append(f"variant {v}: the shortest step does not start further from the lowest point than the longest")
        # no point and no arrow on the pages of step 1 stands where a step of step 2 lands
        for q in p["places"]:
            way, _ = figures._down(p, q)
            tip = [x + figures.ARROW * w for x, w in zip(q, way)]
            if min(math.dist(a, b) for a in (q, tip) for b in lands) < 0.55:
                out.append(f"variant {v}: the page after step 1 marks an answer of step 2")
    return out

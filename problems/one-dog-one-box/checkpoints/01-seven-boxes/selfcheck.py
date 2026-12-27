"""What the pages of this step say about the list, held against every variant."""
import importlib.util
from pathlib import Path

import templates

PROBLEM = Path(__file__).resolve().parents[2]


def errors():
    spec = importlib.util.spec_from_file_location("figures_of_one_dog", PROBLEM / "figures.py")
    figures = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(figures)
    out = []
    for v in range(templates.count(PROBLEM)):
        p = templates.params(PROBLEM, v)
        said = figures.show(p)
        printed = [[float(c) for c in line.split("&")[2:]] for line in said["lines"].split("\\\\")]
        # the rule once more, on the numbers as they are printed
        owner = {}
        for k, row in enumerate(printed, 1):
            free = [j for j in range(3) if "ABC"[j] not in owner]
            j = max(free, key=lambda j: row[j]) if free else None
            if j is not None and row[j] >= 0.5:
                owner["ABC"[j]] = k
        near, better, between = said["near"], said["better"], said["between"]
        claims = [
            (len(printed) == 7 and len(p["dogs"]) == 3, "there are not seven boxes and three dogs"),
            (sorted(p["scores"], reverse=True) == p["scores"] and len(set(p["scores"])) == 7, "the scores do not fall"),
            (all(abs(x - 0.5) > 0.01 for r in printed for x in r), "the rounding matters"),
            (owner.get(near["dog"]) == near["n"] < better["n"] and better["n"] not in owner.values(), "near and better are not as the page says"),
            (min(printed[near["n"] - 1]["ABC".index(d)] for d in (between["dog"], between["other"])) >= 0.5, "near does not fit both dogs of the pair"),
            (all(max(printed[k - 1]) == float(said[w]["iou"]) and printed[k - 1]["ABC".index(near["dog"])] == max(printed[k - 1])
                 for w, k in (("near", near["n"]), ("better", better["n"]))), "near or better overlaps another dog more"),
            (float(better["iou"]) - float(near["iou"]) >= 0.07, "better does not fit much better"),
            (max(printed[between["n"] - 1]) == float(between["iou"]) and owner.get(between["dog"], 9) < between["n"], "the best dog of between is still free, so it would be a find in VOC too"),
            (owner.get(between["other"]) == between["n"], "between does not claim the dog beside it"),
        ]
        out += [f"variant {v}: {text}" for ok, text in claims if not ok]
    return out

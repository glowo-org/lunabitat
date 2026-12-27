"""What the page after this step says about the two thresholds, held against every variant."""
import importlib.util
from pathlib import Path

import templates

PROBLEM = Path(__file__).resolve().parents[2]


def _owners(printed, threshold):
    """The rule, on the numbers as they are printed: which box claims each dog."""
    owner = {}
    for k, row in enumerate(printed, 1):
        free = [j for j in range(3) if "ABC"[j] not in owner]
        j = max(free, key=lambda j: row[j]) if free else None
        if j is not None and row[j] >= threshold:
            owner["ABC"[j]] = k
    return owner


def errors():
    spec = importlib.util.spec_from_file_location("figures_of_one_dog", PROBLEM / "figures.py")
    figures = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(figures)
    out = []
    for v in range(templates.count(PROBLEM)):
        p = templates.params(PROBLEM, v)
        said = figures.show(p)
        printed = [[float(c) for c in line.split("&")[2:]] for line in said["lines"].split("\\\\")]
        half, strict = _owners(printed, 0.5), _owners(printed, 0.75)
        near, better, also = said["near"], said["better"], said["also"]
        turned = set(strict.values()) - set(half.values())
        old_marks = {k for k in range(1, 8) if k not in half.values() or max(printed[k - 1]) < 0.75}
        claims = [
            (all(abs(x - 0.75) > 0.01 for r in printed for x in r), "the rounding matters"),
            (half[near["dog"]] == near["n"] and near["n"] not in strict.values(), "near keeps its dog"),
            (strict.get(near["dog"]) == better["n"], "better does not claim the dog"),
            (turned == {better["n"]} | ({also["n"]} if also else set()), "another box becomes a find, or one does not"),
            (not also or strict.get(also["dog"]) == also["n"], "the second box claims another dog"),
            (better["n"] in old_marks and not any(printed[k - 1]["ABC".index(near["dog"])] >= 0.75 for k in range(1, 8) if k not in old_marks),
             "with the old marks, the dog looks found"),
            (said["finds"] == len(strict) >= 2 and len(half) == 3, "the counts are wrong"),
        ]
        out += [f"variant {v}: {text}" for ok, text in claims if not ok]
    return out

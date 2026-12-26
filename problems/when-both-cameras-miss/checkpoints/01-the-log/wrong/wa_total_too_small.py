"""Takes the cell "A missed, B saw" for all that A missed, and forgets those that both missed; the same for B."""


def answer(p):
    n, a, b, both = (p["log"][k] for k in ("n", "a", "b", "both"))
    only_a, only_b = a - both, b - both
    return {"given": both / only_a, "expected": only_a * only_b / n}

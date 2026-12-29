"""Moves only the weight with the steeper slope."""

def slopes(p, w):
    """The gradient of k1 w1^2 + k2 w2^2."""
    return [2 * k * x for k, x in zip(p["valley"]["k"], w)]


def step(p, w):
    return [x - p["valley"]["rate"] * g for x, g in zip(w, slopes(p, w))]


def walk(first, one, n=3):
    out = [first]
    for _ in range(n):
        out.append(one(out[-1]))
    return out[1:]


def answer(p):
    def one(w):
        return [x if k == min(p["valley"]["k"]) else new for x, new, k in zip(w, step(p, w), p["valley"]["k"])]

    return {"walk": walk(p["valley"]["start"], one)}

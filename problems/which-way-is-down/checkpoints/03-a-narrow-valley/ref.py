"""Three steps of gradient descent. A point is right near the true walk, and also near where a step from the learner's own
point before it ends: each is judged from the nearer of the two."""
import math


def step(p, w):
    v = p["valley"]
    return [x - v["rate"] * 2 * k * x for x, k in zip(w, v["k"])]  # the slope of k x^2 is 2 k x


def answer(p, got=None):
    start = p["valley"]["start"]
    true = [step(p, start)]
    for _ in range(2):
        true.append(step(p, true[-1]))
    if got is None:
        return {"walk": true}
    sent = [[float(x) for x in q] for q in got["walk"]]
    own = [step(p, before) for before in (start, *sent[:2])]
    return {"walk": [min(both, key=lambda q: math.dist(q, at)) for *both, at in zip(true, own, sent)]}

"""Stories of true and false things, each with what was seen in it and one thing that is asked.

First the stories that a learner knows from the four problems before this one, with numbers that no variant of those
problems has; then small ones, each with one trap; then random ones that grow to 12 things. In every test what was seen
has a chance of at least 1/10: 100,000 played rounds then have a standard error of at most 0.5 / sqrt(10,000) = 0.005,
and the answer may miss by 0.02.

Hidden from the solution, for check.py and visual.py: the names of the things, the samples in words, the chance of every
thing before and after something was seen, the chance of what was seen, and the chance of the asked thing when the seen
ones are only set.
"""
import itertools

import numpy as np

LEAST = 0.1  # the smallest chance of what was seen, as the statement promises


def _worlds(causes, chance):
    """Every world as a row of 0 and 1, and its chance."""
    w = np.array(list(itertools.product((0, 1), repeat=len(causes))))
    values = np.hstack([w, np.zeros((len(w), 1), int)])  # one more column of 0, at -1: the cause that is not there
    true = np.stack([chance[i, values[:, a], values[:, b]] for i, (a, b) in enumerate(causes)], axis=1)
    return w, np.where(w == 1, true, 1 - true).prod(axis=1)


def _test(causes, chance, seen, ask, names=None, about=""):
    causes, chance, seen = np.array(causes, np.int64), np.array(chance, np.float64), np.array(seen, np.int64)
    w, p = _worlds(causes, chance)
    fit = ((seen < 0) | (w == seen)).all(axis=1)
    fits = float(p[fit].sum())
    assert fits >= LEAST - 1e-12 and seen[ask] == -1, (fits, seen, ask)
    forced = np.where((seen >= 0)[:, None, None], seen[:, None, None], chance)
    v, q = _worlds(causes, forced)
    return {"causes": causes, "chance": chance, "seen": seen, "ask": int(ask),
            "_names": np.array(names or [""] * len(causes)), "_about": about, "_before": p @ w, "_after": p[fit] @ w[fit] / fits,
            "_fits": fits, "_set": float(q @ v[:, ask])}


def _story(things, seen, ask, about=""):
    """A test from a story in words. A thing is (name, chance) without a cause, (name, cause, [if false, if true]) with
    one, (name, cause, cause, [[both false, only the second], [only the first, both]]) with two. `seen` is {name: value}."""
    names = [t[0] for t in things]
    causes = [[names.index(c) for c in t[1:-1]] + [-1] * (4 - len(t)) if len(t) > 2 else [-1, -1] for t in things]
    chance = np.zeros((len(things), 2, 2))
    for i, t in enumerate(things):
        if len(t) == 2:
            chance[i, 0, 0] = t[1]
        elif len(t) == 3:
            chance[i, :, 0] = t[2]
        else:
            chance[i] = t[3]
    return _test(causes, chance, [seen.get(n, -1) for n in names], names.index(ask), names, about)


def _attendant(first, second, knows):
    """One of three machines has the prize; the player holds the first; the attendant opens the third."""
    opens = [[0, 1], [0.5, 0]] if knows else [[0.5, 0.5], [0.5, 0.5]]  # the last entry: two prizes, which never happens
    one, two = "the prize is in the first", "the prize is in the second"
    return _story([(one, first), (two, one, [second / (1 - first), 0]), ("he opens the third", one, two, opens),
                   ("the third is empty", one, two, [[0, 1], [1, 0]])],
                  {"he opens the third": 1, "the third is empty": 1}, one,
                  f"One of three machines has the prize: the first with a chance of {first:g}, the second {second:g}, the third {1 - first - second:g}. "
                  f"So if it is not in the first, it is in the second with a chance of {second:g} / {1 - first:g} = {second / (1 - first):g}. "
                  f"You chose the first. The attendant {'knows' if knows else 'does not know'} where the prize is, and opens the third. It is empty.")


def _random(rng, n, signs, crowded=False, least=LEAST, most=1.0):
    """A random story of n things in which seeing matters: the asked chance moves by 0.05 or more, and it is not the one
    that comes out when the seen things are only set. `crowded`: every thing has two causes where it can."""
    while True:
        causes, chance = [], np.zeros((n, 2, 2))
        for i in range(n):
            k = min(i, 2 if crowded else int(rng.integers(0, 3)))
            causes.append([int(c) for c in rng.permutation(i)[:k]] + [-1] * (2 - k))
            some = rng.beta(0.6, 0.6, (2, 2)).round(2)
            chance[i, : 1 + (k > 0), : 1 + (k > 1)] = some[: 1 + (k > 0), : 1 + (k > 1)]
        w, p = _worlds(np.array(causes), chance)
        world = w[rng.choice(len(w), p=p / p.sum())]
        picked = rng.permutation(n)[: signs + 1]
        seen = np.full(n, -1)
        seen[picked[1:]] = world[picked[1:]]
        if not least <= p[((seen < 0) | (w == seen)).all(axis=1)].sum() <= most:
            continue
        t = _test(causes, chance, seen, picked[0])
        after = t["_after"][t["ask"]]
        if abs(after - t["_before"][t["ask"]]) >= 0.05 and abs(after - t["_set"]) >= 0.05 and 0.05 <= after <= 0.95:
            return t


def tests():
    rng = np.random.default_rng(1400)
    fog, a, b = "fog", "camera A misses", "camera B misses"
    t = [
        # the example of the statement
        _story([(fog, 0.2), (a, fog, [0.05, 0.6]), (b, fog, [0.1, 0.5])], {a: 1}, b, "Camera A has missed somebody. Does camera B miss them too?"),
        _story([("generated", 0.1), ("flag", "generated", [0.05, 0.8])], {"flag": 1}, "generated",
               "A picture has a flag. Is it generated?"),
        _attendant(0.4, 0.48, knows=True),
        _attendant(0.4, 0.48, knows=False),
        # one thing, and nothing to see
        _story([("heads", 0.35)], {}, "heads"),
        # nothing seen, but the two misses share a cause: their overall chances must not be multiplied
        _story([(fog, 0.4), (a, fog, [0.1, 0.8]), (b, fog, [0.1, 0.8]), ("both miss", a, b, [[0, 0], [0, 1]])], {}, "both miss"),
        # a sign that did not come
        _story([("generated", 0.4), ("flag", "generated", [0.05, 0.7])], {"flag": 0}, "generated"),
        # two causes of one sign: the rain explains the blur, so the lens is less suspect than after the blur alone
        _story([("the lens is dirty", 0.3), ("it rains", 0.4), ("the picture is blurred", "it rains", "the lens is dirty", [[0.05, 0.9], [0.8, 0.95]])],
               {"the picture is blurred": 1, "it rains": 1}, "the lens is dirty"),
        # three wins of a machine say something about the machine, and the machine about the next pull
        _story([("the better machine", 0.5), *((f"pull {k} pays", "the better machine", [0.35, 0.85]) for k in (1, 2, 3, 4))],
               {"pull 1 pays": 1, "pull 2 pays": 1, "pull 3 pays": 1}, "pull 4 pays"),
        # a message passed on four times: the last copy says something about the first
        _story([("said yes", 0.3), ("copy 1", "said yes", [0.1, 0.95]), ("copy 2", "copy 1", [0.1, 0.95]),
                ("copy 3", "copy 2", [0.1, 0.95]), ("copy 4", "copy 3", [0.1, 0.95])], {"copy 4": 1}, "said yes"),
        # what was seen comes before what is asked, and one seen thing has nothing to do with it: here setting is right
        _story([("it is late", 0.5), (fog, 0.3), (a, fog, [0.1, 0.7]), ("no warning", a, [0.05, 0.9])],
               {"it is late": 1, fog: 1}, "no warning"),
        # exactly one of two switches is on: each alone says nothing, and only both signs together decide
        _story([("switch 1", 0.5), ("switch 2", 0.5), ("the light is on", "switch 1", "switch 2", [[0, 1], [1, 0]]),
                ("switch 2 looks on", "switch 2", [0.1, 0.9])], {"the light is on": 1, "switch 2 looks on": 0}, "switch 1"),
        # the asked thing stands between a seen cause and a seen effect
        _story([(fog, 0.5), (a, fog, [0.2, 0.7]), ("no warning", a, [0.1, 0.9])], {fog: 1, "no warning": 0}, a),
    ]
    for n, signs in ((4, 2), (7, 2), (10, 4)):
        t.append(_random(rng, n, signs))
    # what was seen is as rare as the statement allows: the hardest tests for somebody who plays the story
    t.append(_random(rng, 9, 3, most=0.11))
    t.append(_random(rng, 12, 4, crowded=True))
    return t

"""The three cuts. A photo raises an alarm when its score is the cut or higher, so every cut above one score and up
to the next one does the same: each cut is judged from the place the learner gave it."""


def wishes(crack):
    """For A, B and C the number k of the lowest photo that raises an alarm."""
    cuts = range(len(crack))
    found, alarms = [sum(crack[k:]) for k in cuts], [len(crack) - k for k in cuts]
    a = max(k for k in cuts if found[k] == sum(crack))
    b = min(k for k in cuts if found[k] == alarms[k])
    c = min(k for k in cuts if 3 * found[k] >= 2 * alarms[k])
    return a, b, c


def answer(p, got=None):
    out = []
    for i, k in enumerate(wishes(p["crack"])):
        low, high = p["scores"][k - 1] / 100, p["scores"][k] / 100
        theirs = got["cuts"][i] if got else None
        # outside of its two photos a cut is compared with the middle between them, which is further away than `within`
        out.append(theirs if got and low < theirs <= high else (low + high) / 2)
    return {"cuts": out}

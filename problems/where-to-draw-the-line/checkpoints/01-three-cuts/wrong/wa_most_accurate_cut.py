"""C at the cut with the fewest mistakes of both kinds together, the highest of several."""

def parts(p):
    """Per cut k: cracks found, alarms; and the middle between the photos k - 1 and k."""
    crack, s = p["crack"], [0, *p["scores"], 100]
    cuts = range(len(crack) + 1)
    return cuts, [sum(crack[k:]) for k in cuts], [len(crack) - k for k in cuts], [(s[k] + s[k + 1]) / 200 for k in cuts]


def right(p):
    cuts, found, alarms, _ = parts(p)
    return [max(k for k in cuts if found[k] == found[0]), min(k for k in cuts if found[k] == alarms[k]),
            min(k for k in cuts if 3 * found[k] >= 2 * alarms[k] > 0)]


def answer(p):
    cuts, found, alarms, at = parts(p)
    a, b, _ = right(p)
    best = max(cuts, key=lambda k: (2 * found[k] - alarms[k], k))
    return {"cuts": [at[a], at[b], at[best]]}

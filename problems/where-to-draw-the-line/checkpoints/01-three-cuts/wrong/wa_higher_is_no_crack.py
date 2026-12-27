"""The alarms taken below the cut."""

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
    cuts, _, alarms, at = parts(p)
    crack, n = p["crack"], len(p["crack"])
    found = [sum(crack[:k]) for k in cuts]
    a = min(k for k in cuts if found[k] == sum(crack))
    b = max(k for k in cuts if found[k] == k)
    c = max(k for k in cuts if 3 * found[k] >= 2 * k)
    return {"cuts": [at[a], at[b], at[c]]}

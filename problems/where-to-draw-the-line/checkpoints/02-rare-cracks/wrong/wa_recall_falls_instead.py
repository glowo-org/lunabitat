"""The wrong one of the two numbers falls."""

def counts(p):
    """For A, B and C: cracks found, false alarms; and all the cracks."""
    crack, cuts = p["crack"], range(len(p["crack"]))
    found, false = [sum(crack[k:]) for k in cuts], [crack[k:].count(0) for k in cuts]
    a = max(k for k in cuts if found[k] == sum(crack))
    b = min(k for k in cuts if false[k] == 0)
    c = min(k for k in cuts if found[k] >= 2 * false[k])
    return [(found[k], false[k]) for k in (a, b, c)], sum(crack)


def answer(p):
    cuts, total = counts(p)
    return {"points": [[t / (t + p["times"] * f) * t / total, t / (t + f)] for t, f in cuts]}

"""The points of the three cuts on the second bridge: the same cracks, 5 or 10 times as many photos without one."""


def answer(p):
    crack, cuts = p["crack"], range(len(p["crack"]))
    found, false = [sum(crack[k:]) for k in cuts], [crack[k:].count(0) for k in cuts]
    a = max(k for k in cuts if found[k] == sum(crack))
    b = min(k for k in cuts if false[k] == 0)
    c = min(k for k in cuts if found[k] >= 2 * false[k])
    return {"points": [[found[k] / sum(crack), found[k] / (found[k] + p["times"] * false[k])] for k in (a, b, c)]}

"""Adds the chance of an adjective in the first place and in the second: two adjectives count twice."""


def _adjective(table):
    return sum(w["pct"] for w in table if w["kind"] == "adjective") / 100


def answer(p):
    two = p["two"]
    a, n, m = _adjective(two["first"]), _adjective(two["after_x"]), _adjective(two["after_y"])
    return {"pair": a * n, "some": a + a * n + (1 - a) * m}

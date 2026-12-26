"""Stops at the chance that neither word is an adjective."""


def _adjective(table):
    return sum(w["pct"] for w in table if w["kind"] == "adjective") / 100


def answer(p):
    two = p["two"]
    a, n, m = _adjective(two["first"]), _adjective(two["after_x"]), _adjective(two["after_y"])
    return {"pair": a * n, "some": (1 - a) * (1 - m)}

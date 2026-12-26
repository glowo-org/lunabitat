"""Reads the second table alone: how likely an adjective is once the first word is there."""


def _adjective(table):
    return sum(w["pct"] for w in table if w["kind"] == "adjective") / 100


def answer(p):
    two = p["two"]
    a, n, m = _adjective(two["first"]), _adjective(two["after_x"]), _adjective(two["after_y"])
    return {"pair": n, "some": m}

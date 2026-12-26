"""Follows only the likelier of the two adjectives in the second table."""


def _adjective(table, add=sum):
    return add(w["pct"] for w in table if w["kind"] == "adjective") / 100


def answer(p):
    two = p["two"]
    a, m = _adjective(two["first"]), _adjective(two["after_y"])
    return {"pair": a * _adjective(two["after_x"], max), "some": 1 - (1 - a) * (1 - m)}

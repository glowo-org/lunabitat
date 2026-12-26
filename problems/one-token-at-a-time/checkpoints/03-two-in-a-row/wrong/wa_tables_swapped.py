"""Goes on from each first word with the table that follows the other one."""


def _adjective(table):
    return sum(w["pct"] for w in table if w["kind"] == "adjective") / 100


def answer(p):
    two = p["two"]
    a, n, m = _adjective(two["first"]), _adjective(two["after_x"]), _adjective(two["after_y"])
    return {"pair": a * m, "some": 1 - (1 - a) * (1 - n)}

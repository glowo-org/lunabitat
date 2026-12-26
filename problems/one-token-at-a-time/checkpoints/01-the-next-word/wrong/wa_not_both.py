"""Reads "or" as "one of the two, but not both": the words that are in both events are left out."""


def answer(p):
    one = sum(w["pct"] for w in p["table"] if (w["kind"] == p["kind"]) != (w["word"][0] == p["letter"]))
    lost = p["lost"]
    return {"either": one / 100, "neither": 1 - one / 100, "both": (2 * lost["either"] - lost["A"] - lost["B"]) / 100}

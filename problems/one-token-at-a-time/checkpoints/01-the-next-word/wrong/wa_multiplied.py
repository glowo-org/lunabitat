"""Multiplies the two probabilities for "both", which these two events do not allow."""


def answer(p):
    kind = sum(w["pct"] for w in p["table"] if w["kind"] == p["kind"]) / 100
    letter = sum(w["pct"] for w in p["table"] if w["word"][0] == p["letter"]) / 100
    either = kind + letter - kind * letter
    return {"either": either, "neither": 1 - either, "both": p["lost"]["A"] * p["lost"]["B"] / 10000}

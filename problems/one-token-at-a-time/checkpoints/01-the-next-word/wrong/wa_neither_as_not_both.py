"""Reads "not the one and not the other" as "not both": takes only the words that are in both events off the whole."""


def answer(p):
    is_a, is_b = (lambda w: w["kind"] == p["kind"]), (lambda w: w["word"][0] == p["letter"])
    either = sum(w["pct"] for w in p["table"] if is_a(w) or is_b(w))
    both = sum(w["pct"] for w in p["table"] if is_a(w) and is_b(w))
    lost = p["lost"]
    return {"either": either / 100, "neither": (100 - both) / 100, "both": (lost["A"] + lost["B"] - lost["either"]) / 100}

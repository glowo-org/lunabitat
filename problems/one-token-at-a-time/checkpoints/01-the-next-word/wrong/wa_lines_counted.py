"""Counts lines instead of adding their chances, as if all seven words were equally likely."""


def answer(p):
    n = sum(w["kind"] == p["kind"] or w["word"][0] == p["letter"] for w in p["table"])
    lost = p["lost"]
    return {"either": n / 7, "neither": 1 - n / 7, "both": (lost["A"] + lost["B"] - lost["either"]) / 100}

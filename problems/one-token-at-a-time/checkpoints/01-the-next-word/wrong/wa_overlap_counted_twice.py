"""Adds the two sums, so a word that is in both events counts twice; for the lost table, adds them as well."""


def answer(p):
    kind = sum(w["pct"] for w in p["table"] if w["kind"] == p["kind"])
    letter = sum(w["pct"] for w in p["table"] if w["word"][0] == p["letter"])
    return {"either": (kind + letter) / 100, "neither": 1 - (kind + letter) / 100, "both": (p["lost"]["A"] + p["lost"]["B"]) / 100}

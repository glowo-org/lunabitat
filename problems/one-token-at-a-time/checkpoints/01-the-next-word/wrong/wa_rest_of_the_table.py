"""Right for the first table, but takes what the lost table has outside the two events for "both"."""


def answer(p):
    either = sum(w["pct"] for w in p["table"] if w["kind"] == p["kind"] or w["word"][0] == p["letter"]) / 100
    return {"either": either, "neither": 1 - either, "both": 1 - p["lost"]["either"] / 100}

def answer(p):
    marked = [w["kind"] == p["kind"] or w["word"][0] == p["letter"] for w in p["table"]]
    either = sum(w["pct"] for w, m in zip(p["table"], marked) if m)
    lost = p["lost"]
    return {"either": either / 100, "neither": (100 - either) / 100, "both": (lost["A"] + lost["B"] - lost["either"]) / 100}

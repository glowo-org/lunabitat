"""Divides by the event that is asked about, not by what is left: how much of the kind was kept."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    total = part = 0
    for w in p["table"]:
        if total < 80:
            total += w["pct"]
            part += w["pct"] * (w["kind"] == p["kind2"])
    return {"ban": chance[p["asked"]] / chance[p["banned"]],
            "top": part / sum(w["pct"] for w in p["table"] if w["kind"] == p["kind2"])}

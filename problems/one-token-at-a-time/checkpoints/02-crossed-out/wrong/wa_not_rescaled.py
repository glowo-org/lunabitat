"""Leaves the chances as they were in the whole table: what is left does not add up to 1."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    total = part = 0
    for w in p["table"]:
        if total < 80:
            total += w["pct"]
            part += w["pct"] * (w["kind"] == p["kind2"])
    return {"ban": chance[p["asked"]] / 100, "top": part / 100}

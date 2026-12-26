"""Divides by the 80% of the rule, not by what the kept words really have together."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    total = part = 0
    for w in p["table"]:
        if total < 80:
            total += w["pct"]
            part += w["pct"] * (w["kind"] == p["kind2"])
    return {"ban": chance[p["asked"]] / (100 - chance[p["banned"]]), "top": part / 80}

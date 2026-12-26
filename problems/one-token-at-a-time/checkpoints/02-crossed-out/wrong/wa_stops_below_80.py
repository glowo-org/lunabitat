"""Leaves out the word that takes the sum over 80%: the kept words have less than the rule asks."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    total = part = 0
    for w in p["table"]:
        if total + w["pct"] >= 80:
            break
        total += w["pct"]
        part += w["pct"] * (w["kind"] == p["kind2"])
    return {"ban": chance[p["asked"]] / (100 - chance[p["banned"]]), "top": part / total}

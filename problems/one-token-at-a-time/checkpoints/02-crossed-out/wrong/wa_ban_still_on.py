"""Keeps the word of the first question forbidden in the second one too."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    left = 100 - chance[p["banned"]]
    total = part = 0
    for w in p["table"]:
        if w["word"] != p["banned"] and 100 * total < 80 * left:
            total += w["pct"]
            part += w["pct"] * (w["kind"] == p["kind2"])
    return {"ban": chance[p["asked"]] / left, "top": part / total}

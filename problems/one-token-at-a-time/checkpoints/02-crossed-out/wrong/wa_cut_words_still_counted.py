"""Divides by what is left, but still adds the crossed-out words of the kind above the line."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    total = 0
    for w in p["table"]:
        if total < 80:
            total += w["pct"]
    return {"ban": chance[p["asked"]] / (100 - chance[p["banned"]]),
            "top": sum(w["pct"] for w in p["table"] if w["kind"] == p["kind2"]) / total}

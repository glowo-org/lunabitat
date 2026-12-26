"""With 24% crossed out, adds 24% of itself to each chance that is left: a (1 + b), not a / (1 - b)."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    total = part = 0
    for w in p["table"]:
        if total < 80:
            total += w["pct"]
            part += w["pct"] * (w["kind"] == p["kind2"])
    return {"ban": chance[p["asked"]] / 100 * (1 + chance[p["banned"]] / 100),
            "top": part / 100 * (1 + (100 - total) / 100)}

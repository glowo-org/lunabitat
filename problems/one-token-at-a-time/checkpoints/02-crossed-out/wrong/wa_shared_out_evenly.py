"""Shares the chance of the crossed-out words out evenly among the others, so the proportions change."""


def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}
    kept, total = [], 0
    for w in p["table"]:
        if total < 80:
            kept.append(w)
            total += w["pct"]
    extra = (100 - total) / len(kept)
    return {"ban": (chance[p["asked"]] + chance[p["banned"]] / 6) / 100,
            "top": sum(w["pct"] + extra for w in kept if w["kind"] == p["kind2"]) / 100}

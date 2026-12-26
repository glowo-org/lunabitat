def answer(p):
    chance = {w["word"]: w["pct"] for w in p["table"]}  # from the likeliest word down
    kept, total = [], 0
    for w in p["table"]:
        kept.append(w)
        total += w["pct"]
        if total >= 80:
            break
    return {"ban": chance[p["asked"]] / (100 - chance[p["banned"]]),
            "top": sum(w["pct"] for w in kept if w["kind"] == p["kind2"]) / total}

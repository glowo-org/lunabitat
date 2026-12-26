"""Counts the lines that are left, as if they were equally likely."""


def answer(p):
    kept, total = [], 0
    for w in p["table"]:
        if total < 80:
            kept.append(w)
            total += w["pct"]
    return {"ban": 1 / 6, "top": sum(w["kind"] == p["kind2"] for w in kept) / len(kept)}

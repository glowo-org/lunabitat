def answer(p):
    # every pixel changes by the whole limit, each in its own direction: the sizes of the slopes add up
    return {"limit": abs(p["z0"]) / sum(abs(s) * n for s, n in p["groups"])}

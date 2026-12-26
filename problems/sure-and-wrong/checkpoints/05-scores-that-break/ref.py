import math


def answer(p):
    out = []
    for photo in p["photos"]:
        m = -photo["z"] if photo["bird"] else photo["z"]  # how far the score is on the wrong side
        out.append(max(m, 0) + math.log1p(math.exp(-abs(m))))  # ln(1 + e^m), with no exponent above 0
    return {"losses": out}

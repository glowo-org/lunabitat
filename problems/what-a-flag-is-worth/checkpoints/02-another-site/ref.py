def answer(p):
    s, h, a = p["common"], p["hit"], p["mistaken"]
    flagged = s * h + (100 - s) * a                     # in 10,000 uploads
    missed, passed = s * (100 - h), (100 - s) * (100 - a)
    return {"worth": s * h / flagged, "quiet": 1000 * missed / (missed + passed)}

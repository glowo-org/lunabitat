"""The length of the best push over all pixels, not the largest change of one."""

import math


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / math.sqrt(sum(s * s * n for s, n in groups))}

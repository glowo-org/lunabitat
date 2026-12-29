"""The length that the push of two pixels would need."""

import math


def answer(p):
    z, groups = abs(p["z0"]), p["groups"]
    return {"limit": z / math.hypot(groups[0][0], groups[1][0])}

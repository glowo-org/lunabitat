"""Takes e^|z| out of every sum, as if every photo were on the wrong side."""

import math


def loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def answer(p):
    return {"losses": [loss(abs(m)) for photo in p["photos"] for m in [-photo["z"] if photo["bird"] else photo["z"]]]}

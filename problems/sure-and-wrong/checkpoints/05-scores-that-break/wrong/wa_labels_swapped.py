"""-ln p for the photos without a bird, -ln(1 - p) for those with one."""

import math


def loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def answer(p):
    return {"losses": [loss(-m) for photo in p["photos"] for m in [-photo["z"] if photo["bird"] else photo["z"]]]}

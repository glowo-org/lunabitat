"""-ln p for every photo, whatever its label."""

import math


def loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def answer(p):
    return {"losses": [loss(-photo["z"]) for photo in p["photos"] for m in [-photo["z"] if photo["bird"] else photo["z"]]]}

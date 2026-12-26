"""Keeps the score between -500 and 500, as many hand-written sigmoids do: the photo in the hundreds costs 500."""

import math


def loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def answer(p):
    return {"losses": [loss(max(-500, min(500, -photo["z"] if photo["bird"] else photo["z"]))) for photo in p["photos"]]}

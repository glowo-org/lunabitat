"""Keeps the probability between 1e-7 and 1 - 1e-7, as some programs do: no photo costs more than 16.1."""

import math


def loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def answer(p):
    return {"losses": [min(max(loss(m), -math.log(1 - 1e-7)), -math.log(1e-7)) for photo in p["photos"] for m in [-photo["z"] if photo["bird"] else photo["z"]]]}

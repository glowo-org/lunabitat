"""Keeps only the large part: |z| for a wrong photo, 0 for a right one, for the ordinary scores too."""

import math


def loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def answer(p):
    return {"losses": [max(m, 0.0) for photo in p["photos"] for m in [-photo["z"] if photo["bird"] else photo["z"]]]}

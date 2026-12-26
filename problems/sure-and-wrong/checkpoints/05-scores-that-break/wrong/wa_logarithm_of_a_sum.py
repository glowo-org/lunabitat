"""ln(1 + e^m) = ln 1 + ln e^m = m: a photo that is right gets a negative loss."""

import math


def loss(m):
    return max(m, 0) + math.log1p(math.exp(-abs(m)))


def answer(p):
    return {"losses": [m for photo in p["photos"] for m in [-photo["z"] if photo["bird"] else photo["z"]]]}

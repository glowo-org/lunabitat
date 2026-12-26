"""Reads both rates of the generated pictures the wrong way round: flagged for `worth`, missed for `quiet`."""


def answer(p):
    return {"worth": p["hit"] / 100, "quiet": 10 * (100 - p["hit"])}

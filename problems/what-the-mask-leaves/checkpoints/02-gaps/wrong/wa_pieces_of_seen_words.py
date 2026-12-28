"""The pieces that are left between the gaps."""


def answer(p):
    n, c = p["words"], p["chance"] / 100
    return {"gaps": (1 - c) + (n - 1) * c * (1 - c)}

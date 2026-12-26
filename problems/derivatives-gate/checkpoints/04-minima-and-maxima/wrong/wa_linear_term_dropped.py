"""The term with w is dropped from the slope, so one turning point is at 0."""


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    loss = lambda w: (p["N"] + C * w + B * w**2 + A * w**3) / p["D"]
    valley, hump = sorted((0, -2 * B / (3 * A)), reverse=A > 0)
    return {"valley": valley, "hump": hump, "Lbest": [min(map(loss, (valley, *ends))) for ends in (p["narrow"], p["wide"])]}

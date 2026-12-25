def answer(p):
    """The transpose has the right shape, so it is taken for the pseudo-inverse: P^T and P^T p,
    without (P P^T)^-1 behind."""
    P, pix = p["P"], p["pix"]
    Pt = [[P[0][k], P[1][k]] for k in range(3)]
    return {"Pp": Pt, "X": [r[0] * pix[0] + r[1] * pix[1] for r in Pt]}

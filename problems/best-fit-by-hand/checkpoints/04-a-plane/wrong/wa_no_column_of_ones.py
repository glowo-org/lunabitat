# A without its column of ones: rows (x_i, y_i), so the plane is d = u x + v y and must pass through
# the pixel (0, 0) with disparity 0. h is typed as 0, and the disparity at Q is u x + v y.
from fractions import Fraction


def answer(p):
    pix, dis = p["pix"], p["dis"]
    sxx = sum(Fraction(x * x) for x, _ in pix)
    syy = sum(Fraction(y * y) for _, y in pix)
    sxy = sum(Fraction(x * y) for x, y in pix)
    sxd = sum(Fraction(x * d) for (x, _), d in zip(pix, dis))
    syd = sum(Fraction(y * d) for (_, y), d in zip(pix, dis))
    det = sxx * syy - sxy * sxy
    u, v = (syy * sxd - sxy * syd) / det, (sxx * syd - sxy * sxd) / det
    qx, qy = p["Q"]
    return {"plane": [float(u), float(v), 0.0], "d": float(u * qx + v * qy)}

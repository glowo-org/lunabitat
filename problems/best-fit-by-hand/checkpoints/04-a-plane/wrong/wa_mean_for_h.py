# The centring trick left half done: u and v from the pixels with their centroid subtracted
# (right), then the mean disparity typed for h. The mean is the disparity at the centroid, not at
# the pixel (0, 0). The disparity at Q follows that plane.
from fractions import Fraction


def answer(p):
    pix, dis, n = p["pix"], p["dis"], len(p["pix"])
    cx, cy, cd = Fraction(sum(x for x, _ in pix), n), Fraction(sum(y for _, y in pix), n), Fraction(sum(dis), n)
    sxx = sum((x - cx) ** 2 for x, _ in pix)
    syy = sum((y - cy) ** 2 for _, y in pix)
    sxy = sum((x - cx) * (y - cy) for x, y in pix)
    sxd = sum((x - cx) * (d - cd) for (x, _), d in zip(pix, dis))
    syd = sum((y - cy) * (d - cd) for (_, y), d in zip(pix, dis))
    det = sxx * syy - sxy * sxy
    u, v = (syy * sxd - sxy * syd) / det, (sxx * syd - sxy * sxd) / det
    qx, qy = p["Q"]
    return {"plane": [float(u), float(v), float(cd)], "d": float(u * qx + v * qy + cd)}

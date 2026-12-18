# The columns of A in the order (y, x, 1), and the solution typed as it comes out: v in the box
# of u and u in the box of v. The disparity at Q, worked out with the right pairing, is right.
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
    h = cd - u * cx - v * cy
    qx, qy = p["Q"]
    return {"plane": [float(v), float(u), float(h)], "d": float(u * qx + v * qy + h)}

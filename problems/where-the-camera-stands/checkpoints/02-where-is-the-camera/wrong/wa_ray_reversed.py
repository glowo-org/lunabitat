# The direction turned back with the sign of the origin: -M^T d. The minus belongs to the origin, which
# comes from M X + v = 0; a direction is only turned. (The origin is right.)
from fractions import Fraction


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def parts(p):
    """The rotation M of the pose (one frame = M times the other frame + v), v and the direction d.
    In the mode "w2c" M is R and v is t; in the mode "c2w" M is Q and v is the camera's place C."""
    pose = p["pose"]
    M = [[Fraction(x, pose["den"]) for x in row] for row in pose["N"]]
    return M, pose["v"], pose["d"]


def floats(v):
    return [float(x) for x in v]


def answer(p):
    M, v, d = parts(p)
    Mt = transpose(M)
    return {"origin": floats(-x for x in apply(Mt, v)), "ray": floats(-x for x in apply(Mt, d))}

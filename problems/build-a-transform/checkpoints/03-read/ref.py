import math


def read(M, sign):
    """The first column of M is where e_1 lands: its length is the scale, and its angle, counted
    from the x axis towards the y axis, is the angle of the turn."""
    a, b = M[0][0], M[1][0]
    return math.sqrt(a * a + b * b), sign * math.degrees(math.atan2(b, a))


def answer(p):
    r = p["read"]
    # from x towards y is counter-clockwise to the eye when y is up, clockwise when y is down
    towards_y = "counter-clockwise" if r["frame"] == "paper" else "clockwise"
    sign = 1 if r["sense"] == towards_y else -1
    scale_A, angle_A = read(r["A"], sign)
    scale_B, angle_B = read(r["B"], sign)
    return {"scale_A": scale_A, "angle_A": angle_A, "scale_B": scale_B, "angle_B": angle_B}

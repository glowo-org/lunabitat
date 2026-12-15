import math


def answer(p):
    """The columns of B are where it sends e_1 and e_2. Angles count from the positive x axis
    towards the positive y axis. The page works on a screen, where y points down: to the eye
    that sense is clockwise, and what the eye calls "up" is towards -y.

    turn    by t: e_1 lands at the angle t and e_2 at 90 + t on the unit circle.
    mirror  in the line at the angle s: an arrow at alpha comes back at 2 s - alpha, so e_1 lands
            at 2 s and e_2 at 2 s - 90.
    shear   along x: a point slides along x by k times its y. The named point has x = 0 and
            y = +-dist, and has to slide by +-slide: that gives k. e_1 stays, e_2 lands on (k, 1).
            Along y the two coordinates exchange their roles: e_2 stays, e_1 lands on (1, k)."""
    up = -1                                                  # y points down
    if p["kind"] == "turn":
        t = math.radians(p["deg"]) * (up if p["sense"] == "counter-clockwise" else -up)
        e1 = [math.cos(t), math.sin(t)]
        e2 = [math.cos(t + math.pi / 2), math.sin(t + math.pi / 2)]
    elif p["kind"] == "mirror":
        s = math.radians(p["deg"]) * (up if p["slope"] == "rises" else -up)
        e1 = [math.cos(2 * s), math.sin(2 * s)]
        e2 = [math.cos(2 * s - math.pi / 2), math.sin(2 * s - math.pi / 2)]
    elif p["axis"] == "x":
        y = up * p["dist"]                                   # the point seen `dist` above the origin
        k = (p["slide"] if p["toward"] == "right" else -p["slide"]) / y
        e1, e2 = [1, 0], [k, 1]
    else:
        x = p["dist"]                                        # the point `dist` to the right of the origin
        k = up * (p["slide"] if p["toward"] == "up" else -p["slide"]) / x
        e1, e2 = [1, k], [0, 1]
    return {"B": [[e1[0], e2[0]],
                  [e1[1], e2[1]]]}

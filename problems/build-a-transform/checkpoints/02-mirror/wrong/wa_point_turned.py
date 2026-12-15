# M is right, but the point is turned by twice the line's angle instead of mirrored: the same
# confusion of a mirror with a turn, made on the point only.
import math


def line_angle(mirror):
    rising_is_towards_y = mirror["frame"] == "paper"
    return math.radians(mirror["deg"] if (mirror["slope"] == "rises") == rising_is_towards_y else -mirror["deg"])


def answer(p):
    mirror = p["mirror"]
    c, s = math.cos(2 * line_angle(mirror)), math.sin(2 * line_angle(mirror))
    q = mirror["point"]
    return {"M": [[c, s], [s, -c]],
            "m": [q[0] * c - q[1] * s, q[0] * s + q[1] * c]}

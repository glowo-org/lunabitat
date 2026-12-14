# The mirror written as the turn by twice the line's angle: e_1 lands where it should, but e_2 is
# carried round with it instead of being flipped. The mirror image of the point is kept right.
import math


def line_angle(mirror):
    rising_is_towards_y = mirror["frame"] == "paper"
    return math.radians(mirror["deg"] if (mirror["slope"] == "rises") == rising_is_towards_y else -mirror["deg"])


def answer(p):
    mirror = p["mirror"]
    c, s = math.cos(2 * line_angle(mirror)), math.sin(2 * line_angle(mirror))
    q = mirror["point"]
    return {"M": [[c, -s], [s, c]],
            "m": [q[0] * c + q[1] * s, q[0] * s - q[1] * c]}

# The mirror line taken with the opposite slope: a line that rises on the screen read as one that
# rises on paper (the direction of y not looked at), or "falls" read as "rises". The mirror image
# of the point is kept right.
import math


def line_angle(mirror):
    rising_is_towards_y = mirror["frame"] == "paper"
    return math.radians(mirror["deg"] if (mirror["slope"] == "rises") == rising_is_towards_y else -mirror["deg"])


def answer(p):
    mirror = p["mirror"]
    c, s = math.cos(2 * line_angle(mirror)), math.sin(2 * line_angle(mirror))
    q = mirror["point"]
    return {"M": [[c, -s], [-s, -c]],
            "m": [q[0] * c + q[1] * s, q[0] * s - q[1] * c]}

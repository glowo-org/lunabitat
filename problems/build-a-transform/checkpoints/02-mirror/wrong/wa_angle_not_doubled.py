# The right pattern of signs with the line's own angle in it, not twice that angle: e_1 is sent
# onto the mirror line instead of across it. The mirror image of the point is kept right.
import math


def line_angle(mirror):
    rising_is_towards_y = mirror["frame"] == "paper"
    return math.radians(mirror["deg"] if (mirror["slope"] == "rises") == rising_is_towards_y else -mirror["deg"])


def answer(p):
    mirror = p["mirror"]
    c1, s1 = math.cos(line_angle(mirror)), math.sin(line_angle(mirror))
    c, s = math.cos(2 * line_angle(mirror)), math.sin(2 * line_angle(mirror))
    q = mirror["point"]
    return {"M": [[c1, s1], [s1, -c1]],
            "m": [q[0] * c + q[1] * s, q[0] * s - q[1] * c]}

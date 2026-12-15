import math


def answer(p):
    """Angles count from the x axis towards the y axis. A line that rises to the right, as the eye
    sees it, points towards +y when y is up (paper) and towards -y when y is down (an image), so
    the mirror line is at s = +deg or -deg. The line stays halfway between an arrow and its image:
    an arrow at the angle alpha comes back at 2 s - alpha. e_1 (0 degrees) lands at 2 s and e_2
    (90 degrees) at 2 s - 90; the two landing points are the columns, and Q follows them."""
    mirror = p["mirror"]
    rising_is_towards_y = mirror["frame"] == "paper"
    s = math.radians(mirror["deg"] if (mirror["slope"] == "rises") == rising_is_towards_y else -mirror["deg"])
    e1 = [math.cos(2 * s), math.sin(2 * s)]
    e2 = [math.cos(2 * s - math.pi / 2), math.sin(2 * s - math.pi / 2)]
    q = mirror["point"]
    return {"M": [[e1[0], e2[0]],
                  [e1[1], e2[1]]],
            "m": [q[0] * e1[r] + q[1] * e2[r] for r in range(2)]}

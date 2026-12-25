import math


def answer(p):
    """The slip: a camera looks along its z axis, so (0, 0, 1). That holds in the camera's own frame,
    not in the frame of the scene."""
    r1, r2 = p["P"]
    a, b, d = (sum(x * y for x, y in zip(u, v)) for u, v in ((r1, r1), (r1, r2), (r2, r2)))
    mean, gap = (a + d) / 2, math.hypot((a - d) / 2, b)
    return {"sigmas": [math.sqrt(mean + gap), math.sqrt(mean - gap)], "look": [0, 0, 1], "u1": [b, mean + gap - a]}

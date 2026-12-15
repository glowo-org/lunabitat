import math


def answer(p):
    """e_1 sits at 0 degrees on the unit circle and e_2 at 90, counted from the x axis towards the
    y axis. To the eye that direction is counter-clockwise when y points up (paper) and clockwise
    when y points down (an image), so the turn adds t = +deg or -deg to both angles. The two
    landing points are the columns, and K follows them."""
    turn = p["turn"]
    towards_y = "counter-clockwise" if turn["frame"] == "paper" else "clockwise"
    t = math.radians(turn["deg"] if turn["sense"] == towards_y else -turn["deg"])
    e1 = [math.cos(t), math.sin(t)]
    e2 = [math.cos(t + math.pi / 2), math.sin(t + math.pi / 2)]
    k = turn["point"]
    return {"R": [[e1[0], e2[0]],
                  [e1[1], e2[1]]],
            "k": [k[0] * e1[r] + k[1] * e2[r] for r in range(2)]}

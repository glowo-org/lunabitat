def solve():
    # Mistake: the sweep walks to the right, so a chain to the left must be lost. But this one also
    # goes down with every step, and the row below is always asked later.
    return [
        "............",
        "........#...",
        ".......o....",
        "......o.....",
        ".....o......",
        "....o.......",
        "............",
        "............",
        "............",
        "............",
        "............",
        "............",
    ]

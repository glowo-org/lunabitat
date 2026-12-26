def solve():
    # Mistake: a weak pixel above the strong one is asked before it. But strong pixels are kept before the
    # sweep starts, so the first step works in every direction.
    return [
        "............",
        "............",
        "............",
        "............",
        ".....ooo....",
        ".....o#o....",
        ".....ooo....",
        "............",
        "............",
        "............",
        "............",
        "............",
    ]

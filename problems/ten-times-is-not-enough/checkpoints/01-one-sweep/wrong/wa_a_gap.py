def solve():
    # Mistake: a chain that goes up, but with a gap after its first pixel. The upper part is not joined to
    # the strong pixel, and the right answer drops it too.
    return [
        "............",
        "......o.....",
        "......o.....",
        "......o.....",
        "............",
        "......o.....",
        "......#.....",
        "............",
        "............",
        "............",
        "............",
        "............",
    ]

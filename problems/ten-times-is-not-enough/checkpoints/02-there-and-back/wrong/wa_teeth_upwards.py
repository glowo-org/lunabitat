def solve():
    # Mistake: teeth again, but the chain climbs up while it goes left and right. All its steps run against the
    # forward sweep, so the first backward one follows them all: 2 sweeps.
    return [
        "......o.....",
        ".....o......",
        "......o.....",
        ".....o......",
        "......o.....",
        ".....o......",
        "......o.....",
        ".....o......",
        "......o.....",
        ".....o......",
        "......o.....",
        ".....#......",
    ]

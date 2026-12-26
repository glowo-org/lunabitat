def solve():
    # Mistake: the longest chain that fits, up one column and down the next. It has 77 weak pixels, but a whole
    # column costs only one sweep: 7 sweeps.
    return [
        "ooo.ooo.ooo.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "o.o.o.o.o.o.",
        "#.ooo.ooo.oo",
    ]

---
title: Twelve sweeps
kind: code
samples: [0]
sample_expected: false
tl_min: 10
---
The author has repaired the program:

```python
PIXELS = [(y, x) for y in range(12) for x in range(12)]  # row by row, from the top

def near(kept, y, x):
    """Is one of the 8 neighbours kept?"""
    return any((y + i, x + j) in kept for i in (-1, 0, 1) for j in (-1, 0, 1))

def keep(m):
    """Thank you for your map! A chain can run against my sweep.
    So now I sweep forward and backward, and I do it six times, to be safe.
    I tried 10,000 random maps, and it was right on every one."""
    kept = {(y, x) for y, x in PIXELS if m[y][x] == "#"}
    for _ in range(6):
        for y, x in PIXELS + PIXELS[::-1]:  # forward, then backward
            if m[y][x] == "o" and near(kept, y, x):
                kept.add((y, x))
    return kept
```

The 10,000 maps had one strong pixel each, and anything from a few weak pixels to more than half of the map. The program really is right on all of them. Find a map on which it is wrong.

## What counts as a sweep

One walk over all the pixels is one sweep. The first is a **forward** sweep: row by row, from the top left to the bottom right. The second is a **backward** sweep: the same way in reverse, from the bottom right to the top left. The third is a forward one again, and so on. So this program makes 12 sweeps.

Your map **needs** 5 sweeps if the fifth one keeps the last pixel that must be kept.

![A map that needs 2 sweeps. Blue: kept by a forward sweep. Orange: kept by a backward sweep. The number says in which sweep.](figure:two_sweeps)

## Task

```python
def solve() -> list[str]
```

`solve` has no arguments. Return a map that needs more than 12 sweeps, as a list of 12 strings:

- each string has 12 characters, only `#`, `o` and `.`;
- there is exactly one `#`;
- there may be as many `o` as you like.

You can type the map, or let your code make it: `solve` may run for 10 seconds.

## Judging

Your score is the number of sweeps that your map needs. You pass with **13 sweeps** or more, because then the program stops too early and loses a pixel. More is better: how many can you get? After every try, the result page shows in which sweep each pixel is kept.

## Example

```python
def solve():
    return [
        "............",
        "..o.........",
        "...o........",
        "...o........",
        "....o#......",
        "............",
        "............",
        "............",
        "............",
        "............",
        "............",
        "............",
    ]
```

This is the map of the figure. The first sweep keeps only the pixel beside the strong one, and the second keeps the other three. The map needs 2 sweeps, so its score is 2, and it does not break the program.

<!-- hints -->
On the result page, where do the numbers go up?

<!-- hint -->
How few `o` for one more sweep?

<!-- hint -->
Does your chain have a shortcut somewhere?
<!-- /hints -->

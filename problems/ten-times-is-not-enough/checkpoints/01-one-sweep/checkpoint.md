---
title: One sweep
kind: code
samples: [0]
sample_expected: false
tl_min: 10
---
Here a picture after the two thresholds is a **map** of 12 rows with 12 characters each. `#` is a strong pixel, `o` is a weak one, and `.` is neither. Two pixels are neighbours if they touch, also at a corner. So a pixel has up to 8 neighbours.

A weak pixel must be kept if a chain of weak pixels joins it to a strong one. In the chain, each pixel is a neighbour of the next. A weak pixel right beside a strong one is kept too.

This program goes over the map once, row by row, each row from left to right. Such a walk is called a **sweep**. At each weak pixel it asks one question: is a neighbour already kept?

```python
PIXELS = [(y, x) for y in range(12) for x in range(12)]  # row by row, from the top

def near(kept, y, x):
    """Is one of the 8 neighbours kept?"""
    return any((y + i, x + j) in kept for i in (-1, 0, 1) for j in (-1, 0, 1))

def keep(m):
    """No search needed! A pixel that is kept is seen by the pixels after it.
    So the sweep follows the whole chain, and one sweep is enough."""
    kept = {(y, x) for y, x in PIXELS if m[y][x] == "#"}
    for y, x in PIXELS:
        if m[y][x] == "o" and near(kept, y, x):
            kept.add((y, x))
    return kept
```

`m` is the map, and `m[y][x]` is the pixel in row `y` and column `x`.

![The sweep (gray arrows) in the top left corner of the Example. Black: the strong pixel. Blue: the weak pixels that the sweep keeps, first a, then b, c and d.](figure:one_sweep)

On the Example below, the program is right. But there are maps on which it loses a pixel that must be kept.

## Task

```python
def solve() -> list[str]
```

`solve` has no arguments. Return a map on which this program loses a pixel, as a list of 12 strings:

- each string has 12 characters, only `#`, `o` and `.`;
- there is exactly one `#`;
- there are at most 8 `o`, so that everybody can see at once what goes wrong.

You can type the map, or let your code make it: `solve` may run for 10 seconds.

## Judging

You pass if the program loses at least one pixel of your map that must be kept. After every try, the result page shows your map, with the pixels that the program keeps and those that it loses.

## Example

```python
def solve():
    return [
        "............",
        ".#o.........",
        "...o........",
        "...o........",
        "....o.......",
        "............",
        "............",
        "............",
        "........oo..",
        "............",
        "............",
        "............",
    ]
```

This is a map as the task wants it, but it does not break the program. A chain joins four weak pixels to the strong one, and the sweep keeps all four. No chain joins the two others to it. They must not be kept, and the program does not keep them.

<!-- hints -->
Who is asked first: a pixel, or the neighbour it needs?

<!-- hint -->
Two `o` are enough. Where could they go?
<!-- /hints -->

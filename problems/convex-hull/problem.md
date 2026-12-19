---
title: Convex Hull of a Shape
tier: 1
rating: 1300
tags: [geometry, shape, sorting]
similar: [blob-moments, classify-shapes]
skills: [convex-hull]
gist: Vertices of the convex hull of a binary shape's pixels, no collinear points, counter-clockwise on screen from the leftmost.
composer: Fable 5.2
reviewer: Opus 5.5
samples: 3
tl_factor: 10
---
Stretch a rubber band around a shape and let go: it snaps onto the **convex hull**.

![Grey: the pixels of two shapes, the **foreground**; a dot marks each centre. Green: the rubber band around the centres. **Solidity**: foreground pixels ÷ pixels whose centre is inside the band or on it.](figure:rubber_band)

The gaps between a hand and its hull (convexity defects) are how classical programs count spread fingers. Solidity sums them up in one number; the samples show it too.

## What to return

Each foreground pixel counts as one **point** $(x, y)$, its centre: $x$ is the column, $y$ the row. The hull is the smallest convex polygon (one without dents) that contains them all. Return its corners, the **vertices**.

![The mask of the Example. Green: the hull and the way round it. White dots: no turn, so no vertex.](figure:walk_round)

- **Vertices only.** Leave out every point that lies on an edge between two vertices.
- **Start** at the vertex with the smallest $x$. If several share it, the smallest $y$ among them.
- **Direction: counter-clockwise as you see it on the screen**, where $y$ grows downwards. From the start, go right along the bottom (straight down first if the left side is vertical), then back along the top.
- **One foreground pixel:** return that one point.
- **All foreground pixels on one straight line**, in any direction: return the two ends of the segment, starting as above.

## Which way does it turn?

Walk from $a$ to $b$ to $c$, and compute the cross product of the two steps:

$$
d = (b_x - a_x) \cdot (c_y - b_y) - (b_y - a_y) \cdot (c_x - b_x)
$$

![Three walks over pixels of the Example, $y$ down. The sign of $d$ says which way you turn at $b$. Dashed: straight on.](figure:three_turns)

When the hull is a polygon, $d < 0$ for any three consecutive vertices (after the last comes the first). Textbooks draw $y$ upwards, where a counter-clockwise turn has $d > 0$; on a screen the sign flips. *Normals, Areas and Lines Through Points* shows why.

## Task

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` has shape `(H, W)`, dtype `bool`, $1 \le H, W \le 2048$, with at least 1 and at most 200 000 foreground pixels (`True`). They need not be connected.
- Return a `(K, 2)` integer array with one row $[x, y]$ per hull vertex, in the order above. It must match exactly.

## Example

```python
mask = np.array([[0, 1, 1, 0, 0],
                 [1, 1, 1, 1, 0],
                 [0, 1, 1, 1, 1],
                 [0, 0, 1, 0, 0]], bool)
solve(mask)
# [[0, 1],
#  [2, 3],
#  [4, 2],
#  [2, 0],
#  [1, 0]]
```

The first of the three walks above turns at `(2, 3)`, coming from `(0, 1)` and going on to `(4, 2)`:

$$
d = (2 - 0) \cdot (2 - 3) - (3 - 1) \cdot (4 - 2) = -2 - 4 = -6
$$

## Note

Gift wrapping scans all $N$ pixels to find each of the $K$ vertices: $O(N \cdot K)$. A large disc can have hundreds of vertices, too many for such scans in a Python loop.

**Andrew's monotone chain** needs one sort, by $x$ then $y$, and two sweeps: left to right for the bottom, right to left for the top. Each sweep keeps a stack, the outline so far. While its last two points and the new one do not turn counter-clockwise, pop the last point.

![One moment of the first sweep, $y$ down. After the pop the turn is counter-clockwise, so the new point joins.](figure:one_pop)

- Stay in integers and compare $d$ with exactly 0. Angles, slopes and normalised vectors need a tolerance, and no tolerance is right: between two edges 1000 pixels long, a real turn can be as small as a millionth of a radian.
- In each row, only the leftmost and the rightmost foreground pixel can be vertices.
- Sweep over Python ints (`.tolist()`): numpy scalars in a Python loop are two to five times slower.
- OpenCV calls this order `clockwise=True`: its documentation assumes $y$ points up.

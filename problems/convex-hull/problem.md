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
Stretch a rubber band around a shape and let go. The band snaps tight, and the outline it takes is the **convex hull** of the shape.

![An open hand made of pixels (gray) and its convex hull (green). The band touches the fingertips and passes straight over the gaps between the fingers.](figure:rubber_band)

Look at what the band leaves empty. The **solidity**, shape area ÷ hull area, measures this: close to 1 for a disc or a square, far lower for a star. The hand above fills 64 of the 79 pixels whose centre is inside its hull, so its solidity is about 0.81. The gaps are called **convexity defects**, and programs from before deep learning count raised fingers with them.

**The points.** Each foreground pixel counts as one point $(x, y)$, its centre: $x$ is the column, counted to the right, and $y$ is the row, counted down. The convex hull is the smallest convex polygon that contains all these points. Notice in the picture that the band goes through the centres of the outer pixels, not around their corners.

**The vertices.** You return only the hull's **vertices**: the points where the outline really turns. A point that lies on a hull edge, between two vertices, is not a vertex.

![The vertices, numbered in the order you return them. The walk starts at the purple point and follows the arrows. The hollow points lie on an edge, so they are not in the list.](figure:walk)

**The order.** Your list is a walk around the hull.

- **Start** at the vertex with the smallest $x$. If several vertices share it, take the one with the smallest $y$ among them, the highest on the screen. In the picture, 1 and 2 share column 0, and the walk starts at the upper one.
- Go round **counter-clockwise as the image appears on screen**, where $y$ grows downwards. So the walk first goes down and to the right, along the bottom of the shape (straight down first if the left side is a vertical edge). Then it comes back along the top.

**The sign of a turn.** On this walk you turn left, as someone walking along it, at every vertex. A formula can check it. Go from $a$ to $b$, then from $b$ to $c$, and compute

$$
d = (b_x - a_x) \cdot (c_y - b_y) - (b_y - a_y) \cdot (c_x - b_x)
$$

This is the 2D cross product of the two steps. On a screen, $d$ is negative for a left turn, positive for a right turn, and 0 when you go straight on.

![Three walks on the screen, $y$ down. Blue: $a$ to $b$. Orange: $b$ to $c$.](figure:turns)

Try the left one: the first step is $(3, 1)$ and the second is $(2, -2)$, so $d = 3 \cdot (-2) - 1 \cdot 2 = -8$. So when the hull is a polygon, any three consecutive vertices $a, b, c$ of your list (the last is followed by the first) must give $d < 0$.

**No polygon.** In two cases there is nothing to walk around:

- a single foreground pixel: the hull is that one point;
- all foreground pixels on one straight line, in any direction: the hull is a segment. Return its two ends, with the same rule for the start.

![One pixel, a slanted line and a vertical line, each with the list to return. The purple point comes first.](figure:no_polygon)

## Task

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` has shape `(H, W)`, dtype `bool`, $1 \le H, W \le 2048$, with at least 1 and at most 200 000 foreground pixels. They need not be connected.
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

![The mask of the example and its hull. Column numbers are on top, row numbers on the left.](figure:example)

The leftmost pixel is $(0, 1)$, so the walk starts there. It goes down to $(2, 3)$ at the bottom, up to $(4, 2)$ on the right, and back along the top through $(2, 0)$ and $(1, 0)$. The pixels $(1, 2)$ and $(3, 1)$ are on the outline too, but in the middle of an edge, so they are left out.

## Note

The direct method, **gift wrapping**, stands at a vertex and looks at every pixel to find the next one. With $N$ pixels and $K$ vertices this costs $O(NK)$. The hull of a large disc has hundreds of vertices, so in a Python loop over every pixel this is too slow.

**Andrew's monotone chain** needs only one sort. Order the points by $x$, then by $y$. Sweep them once from left to right for the bottom of the hull, and once from right to left for the top. Keep the outline so far on a stack. Before you add a point, look at the turn it makes with the last two on the stack. If it is not a left turn, the last one cannot be a vertex: drop it, and look again.

![One step of the sweep along the bottom. The new point $c$ makes a right turn at $b$, so $b$ (red) is inside the hull and is dropped. Gray points were dropped earlier.](figure:one_step)

- Keep $d$ an integer and compare it with exactly zero. Angles, slopes and normalised vectors need a tolerance, and no tolerance is right: between two edges 1000 pixels long, a real turn can be as small as a millionth of a radian.
- A solid shape has far more pixels than its hull can use. In each row, only the leftmost and the rightmost foreground pixel can be vertices.
- Run the sweep on Python ints (`.tolist()`). Arithmetic on numpy scalars inside a Python loop is several times slower.
- Textbooks and OpenCV's documentation draw $y$ upwards, where a left turn is positive. That is why OpenCV calls this order `clockwise=True`.

The sample pictures also give the solidity, counted in pixels: foreground pixels ÷ pixels whose centre is inside the hull.

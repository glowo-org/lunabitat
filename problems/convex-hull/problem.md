---
title: Convex Hull of a Shape
subject: bits-and-bobs
rating: 1300
tags: [geometry, shape, sorting]
similar: [blob-moments, classify-shapes]
skills: [convex-hull]
gist: Vertices of the convex hull of a binary shape's pixels, no collinear points, counter-clockwise on screen from the leftmost.
composer: Fable 5.2
reviewer: Opus 5.5
samples: 3
tl_factor: 10
after_ac: [gift-wrapping, monotone-chain]
---
Stretch a rubber band around a shape and let go: that is its **convex hull**. In this problem you find the hull of the shape in a binary mask.

Comparing a shape with its hull is a classic descriptor. The **solidity**, shape area ÷ hull area, is close to 1 for a disc or a square and far lower for a star or a hand with spread fingers. The gaps between the two (convexity defects) are how classical pipelines count those fingers.

Treat every foreground pixel of the mask as the point $(x, y)$ at its centre: $x$ is the column index, $y$ the row index. The convex hull of these points is the smallest convex polygon that contains them all. Its **vertices** are the points where the outline really turns: a point that lies on a hull edge, between two vertices, is not a vertex.

Return the vertices in this order:

- **Start** from the vertex with the smallest $x$; if two share it, the one with the smaller $y$ (higher on the screen).
- Go round **[counter-clockwise](concept:turn-direction) as the image appears on screen**, where $y$ grows downwards: from the start to the right along the bottom of the shape (straight down first if the left side is a vertical edge), then back along the top.

![The mask of the Example below and its hull, the vertices numbered in the order to return them. The two hollow points lie on an edge, so they are left out.](figure:hull)

Two cases have no polygon:

- a single foreground pixel: the hull is that one point;
- all foreground pixels on one straight line, in any direction: the hull is a segment, return its two ends, starting as above.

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

The picture above shows this mask; the list goes through its vertices 1 to 5.

## Note

[Gift wrapping](concept:gift-wrapping) costs $O(NK)$ for $N$ pixels and $K$ vertices: in a Python loop over every pixel of a large disc, whose hull has hundreds of vertices, that is too slow. [Andrew's monotone chain](concept:monotone-chain) costs little more than one sort of the points.

- Decide every turn with the integer cross product, and compare it with exactly zero. Angles, slopes and normalised vectors need a tolerance, and no tolerance is right: between two edges 1000 pixels long, a real turn can be as small as a millionth of a radian.
- A solid shape has far more pixels than its hull can use: in each row, only the leftmost and the rightmost foreground pixel can be vertices.
- Loop over Python ints (`.tolist()`): arithmetic on numpy scalars inside a Python loop is several times slower.
- OpenCV calls this order `clockwise=True`: its documentation assumes $y$ points up.

The sample pictures also give the solidity: foreground pixels ÷ pixels whose centre is in or on the hull.

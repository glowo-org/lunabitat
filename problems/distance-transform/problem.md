---
title: Distance Transform
subject: bits-and-bobs
rating: 1800
tags: [morphology, separable, geometry]
similar: [binary-opening, connected-components]
skills: [distance-transform]
gist: Exact squared Euclidean distance from every pixel of a mask to the nearest background pixel.
composer: Fable 5.2
reviewer: Opus 5.6
tolerance: 0
samples: [0, 20]
tl_factor: 10
after_ac: [lower-envelope-of-parabolas]
---
The **distance transform** tells every pixel of a binary mask how far it is from the background. Thresholding it erodes the shape by a disk of any radius in one comparison, and its peaks sit near the centres of touching objects, which is where a watershed starts when it splits them. Comparing every pixel with every background pixel is far too slow, but squares add up: the search in two dimensions becomes two passes in one dimension.

`mask` is `True` on the foreground and `False` on the background. For every pixel (row $y$, column $x$), compute the **squared Euclidean distance** to the nearest background pixel:

$$
D[y, x] = \min_{\text{background pixels } (y', x')} \left[ (y - y')^2 + (x - x')^2 \right]
$$

A background pixel is its own nearest, so $D$ is 0 there. The squared distance is an integer, so the answer is exact: no square root, no rounding. Every mask has at least one background pixel, but a single row or column may well have none.

**Why two passes are enough.** All the background pixels of one row $y'$ share the term $(y - y')^2$, so the best of them is simply the nearest in $x$. Let $G[y', x]$ be the distance from column $x$ to the nearest background pixel **of row $y'$**, infinite if that row has none. Then

$$
D[y, x] = \min_{\text{rows } y'} \left[ (y - y')^2 + G[y', x]^2 \right]
$$

![The Example below, background in gray. For the pixel $(1, 1)$, each row offers its nearest background pixel: $y - y'$ in orange, $G$ in blue. Row 1 has none, and row 2 wins: the answer there is 2.](figure:rows_compete)

A pass along every row gives $G$; a pass along every column then reads only that column of $G$. The second pass is not the first one repeated: the squares add up, the distances do not.

## Task

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` has shape `(H, W)`, dtype `bool`, $1 \le H, W \le 2048$, and at least one background (`False`) pixel.
- Return the `(H, W)` integer array $D$. Every value must match exactly.

## Example

```python
mask = np.array([[1, 1, 1, 0],
                 [1, 1, 1, 1],
                 [0, 1, 1, 1]], bool)
solve(mask)
# [[4, 4, 1, 0],
#  [1, 2, 2, 1],
#  [0, 1, 4, 4]]
```

A pixel's own row can win too: $D[0, 1] = 4$ comes from row 0 ($G[0, 1] = 2$), which beats row 2 ($2^2 + 1^2 = 5$).

## Note

- In the second pass, trying every $y'$ for every $y$ costs $O(H)$ per pixel, about $8.6 \cdot 10^9$ steps on the largest test. Even as a numpy loop over the offset $y - y'$ it is at the edge of the time limit: it may pass on one judging machine and not on another.
- In one column, each row offers a parabola in $y$, and $D$ is the [lower envelope of these parabolas](concept:lower-envelope-of-parabolas), which can be found in $O(H)$ for the whole column (Felzenszwalb and Huttenlocher).
- A Python loop down each column is fast enough for that if it works on Python lists, as in *Connected Components*; indexing numpy arrays one element at a time is several times slower.
- Simpler methods are not exact. The city-block and chamfer distances only approximate the Euclidean one, and passing the nearest background pixel from neighbour to neighbour gets a few pixels wrong.

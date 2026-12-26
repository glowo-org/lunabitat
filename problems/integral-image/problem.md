---
title: Integral Image
subject: bits-and-bobs
rating: 800
tags: [integral-image, prefix-sums]
skills: [integral-images]
after_ac: [integral-images]
gist: Build a summed-area table with a leading row and column of zeros.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-9
tl_factor: 3
samples: [0, 6]
---
The **integral image** (summed-area table) stores, at each position, the sum of everything above and to the left. Build this table once, and the sum of any rectangle, however large, takes four lookups. This is the trick behind box filters, fast template matching and the Viola–Jones face detector.

Build it with one extra row of zeros at the top and one extra column of zeros on the left, so that

$$
S[y, x] = \sum_{i=0}^{y-1} \sum_{j=0}^{x-1} \texttt{image}[i, j] \qquad \text{for } 0 \le y \le H,\ 0 \le x \le W
$$

In other words, $S[y, x]$ is the sum of `image[:y, :x]`: row $y$ and column $x$ of the image are not in it.

![The Example below. The green entry of the table, at $y = 1$, $x = 2$, is the sum of the blue pixels: $1 + 2 = 3$. The gray zeros are the extra row and column.](figure:one_entry)

## Task

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, values in $[0, 1]$ (small whole numbers in the Example), $1 \le H, W \le 2048$.
- Return the `(H + 1, W + 1)` table.

## Example

```python
image = np.array([[1, 2], [3, 4]], float)
solve(image)
# [[0, 0, 0],
#  [0, 1, 3],
#  [0, 4, 10]]
```

## Note

The table is a [2D prefix sum](concept:integral-images). A Python loop over all pixels is too slow for the largest images. Next, use the table in *Rectangle Sums* and *Box Filter in Linear Time*.

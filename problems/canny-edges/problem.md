---
title: Canny Edges
subject: cv
rating: 1700
tags: [edges, gradient, hysteresis]
similar: [sobel-magnitude, harris-response, connected-components]
skills: [canny-edge-detection, image-gradients]
gist: Exact Canny edge map of a uint8 image from Sobel gradients, non-maximum suppression in four direction sectors and 8-connected hysteresis, without the blur.
assumes: [image-gradients]
after_ac: [breadth-first-search]
composer: Fable 5.2
reviewer: Opus 5.6
samples: [0, 28]
tl_factor: 8
---
Thresholding the [Sobel magnitude](concept:image-gradients) makes poor edges. A soft boundary lights up as a band several pixels thick, and no single threshold is right: a low one lets noise through, a high one cuts every edge where its contrast dips. The **Canny** detector repairs both with two ideas. **Non-maximum suppression** thins each band to its ridge. **Hysteresis** uses two thresholds, so that a faint stretch of an edge is kept when it is joined to a clear one.

**1. Gradient.** Compute $g_x$ and $g_y$ exactly as in *Sobel Gradient Magnitude*: cross-correlation, replicate padding, the kernel with rows $(-1, 0, 1)$, $(-2, 0, 2)$, $(-1, 0, 1)$ for $g_x$ and its transpose for $g_y$. The magnitude is $M = \sqrt{g_x^2 + g_y^2}$. $x$ is the column, $y$ the row.

**2. Non-maximum suppression.** A pixel survives only if it is a maximum of $M$ along its gradient direction, that is, across the edge. The direction is the angle $\theta = \operatorname{atan2}(g_y, g_x)$ modulo 180° (opposite gradients cross the edge along the same line), rounded to the nearest of 0°, 45°, 90°, 135°: its **sector**. Since $y$ points down, 45° points right and **down**. Each sector names two neighbours of the pixel $(y, x)$:

```
θ                                sector   first neighbour   second neighbour
[0°, 22.5°) or [157.5°, 180°)      0°     (y,   x-1)        (y,   x+1)
[22.5°, 67.5°)                    45°     (y-1, x-1)        (y+1, x+1)
[67.5°, 112.5°)                   90°     (y-1, x)          (y+1, x)
[112.5°, 157.5°)                 135°     (y-1, x+1)        (y+1, x-1)
```

The pixel survives when $M > M(\text{first})$ and $M \ge M(\text{second})$. One comparison is strict and the other is not, so that a tie across an edge leaves one pixel, the first in raster order, not two or none. A neighbour outside the image has magnitude 0. A pixel with $M = 0$ has no direction and never survives.

**3. Hysteresis.** Given two thresholds $\texttt{low} \le \texttt{high}$, a surviving pixel is **strong** if $M \ge \texttt{high}$ and **weak** if $\texttt{low} \le M < \texttt{high}$; survivors below `low` are dropped. The edge map holds every strong pixel, and every weak pixel that is joined to a strong one by a chain of weak pixels, each step of the chain going to one of the 8 neighbours. In other words: of the [8-connected components](concept:connected-components) formed by the weak and strong pixels together, keep those that contain a strong pixel.

![The Example below. Blue: $M \ge \texttt{high}$; orange: from $\texttt{low}$ up to $\texttt{high}$. The crossed pixels have the same $M$ as the orange ones that stay, but no chain joins them to a blue one.](figure:three_steps)

A real Canny detector first blurs the image with a Gaussian, because sensor noise gives every pixel a small random gradient, and thinning alone would leave false edges everywhere. Here you start from the image as given.

## Task

```python
def solve(image: np.ndarray, low: int, high: int) -> np.ndarray
```

- `image` has shape `(H, W)`, dtype `uint8`, $1 \le H, W \le 1024$. Convert it before you subtract: `uint8` arithmetic wraps around.
- `low` and `high` are integers, $1 \le \texttt{low} \le \texttt{high} \le 1000$.
- Return the `(H, W)` boolean edge map. It must match exactly.

## Example

```python
image = np.zeros((5, 9), np.uint8)
image[2:, :4] = 10     # a faint step below row 1, in the left part
image[:, 4:] = 200     # a clear step between columns 3 and 4
image[:, 7:] = 210     # a faint step between columns 6 and 7
solve(image, 30, 150).astype(int)
# [[0, 0, 0, 1, 0, 0, 0, 0, 0],
#  [1, 1, 1, 1, 0, 0, 0, 0, 0],
#  [0, 0, 0, 1, 0, 0, 0, 0, 0],
#  [0, 0, 0, 1, 0, 0, 0, 0, 0],
#  [0, 0, 0, 1, 0, 0, 0, 0, 0]]
```

- The clear step gives $M$ between 760 and 800 in columns 3 and 4. Column 3 is larger, or wins the tie, in every row.
- The faint horizontal step gives $M = 40$ in rows 1 and 2, and row 1 wins the tie. Its three weak pixels are kept: the chain `(1, 0)`, `(1, 1)`, `(1, 2)` ends next to the strong pixel `(1, 3)`.
- The faint vertical step also gives $M = 40$, and column 6 survives thinning. It touches nothing strong, so it is dropped.

## Note

- $g_x$ and $g_y$ are integers here, so $M^2 = g_x^2 + g_y^2$ is exact: compare squares, also with $\texttt{low}^2$ and $\texttt{high}^2$. `np.hypot` can differ in the last bit for two pixels with the same $M^2$, and that decides a tie. The sector boundaries are safe: $\tan 22.5^\circ$ is irrational, so no integer gradient lies exactly on one.
- Thinning needs no loop over pixels: compare $M$ with shifted copies of itself.
- A faint edge can run for thousands of pixels from its only strong stretch, upwards as easily as downwards. One pass over the image does not follow it, and one pass per step of the chain is far too slow. A [breadth-first search](concept:breadth-first-search) from the strong pixels visits edge pixels only.

---
title: K-Means Colour Quantisation
subject: ml
rating: 1200
tags: [segmentation, clustering, color]
similar: [color-histogram, otsu-threshold, box-iou]
skills: [k-means, broadcasting]
assumes: [broadcasting]
gist: Lloyd's k-means on the RGB pixels of an image, from given centres for a fixed number of iterations; each pixel painted with the mean colour of its cluster.
composer: Fable 5.2
reviewer: Opus 5.5
tables: [centers]
samples: [0, 17]
tl_factor: 30
---
A photo holds tens of thousands of different colours, yet a handful of them is often enough to tell its regions apart. **K-means** finds such a palette: $K$ colours, each one the mean of the pixels that are nearer to it than to any other. In this problem you run it on the pixels of an image, then paint every pixel with its palette colour.

Such a painting is called **colour quantisation**, the way a GIF gets down to 256 colours. The map of which pixel took which colour is the simplest segmentation there is.

The pixels are $N = H \cdot W$ points $x_i$ of RGB space, and the palette starts as the given centres $c_0, \dots, c_{K-1}$. One **iteration** of Lloyd's algorithm has two steps, **assign** and **update**.

![One iteration with $K = 3$, then the painting; each dot is a pixel, placed by its red and green values (blue is the same for all). Three green pixels joined $c_0$ and come out red: a second iteration corrects them.](figure:iteration)

**Assign.** Every pixel joins its nearest centre, by squared Euclidean distance over the three channels. The index of that centre is the pixel's label $\ell_i$:

$$\ell_i = \arg\min_k \lVert x_i - c_k \rVert^2$$

If several centres are equally near, the pixel joins the one with the **smallest index** $k$.

**Update.** Every centre moves to the mean colour of the pixels that have just joined it. With $S_k$ the set of pixels whose label is $k$:

$$c_k = \frac{1}{|S_k|} \sum_{i \in S_k} x_i$$

A centre that no pixel joined **stays where it is**: at its current position, which need not be the initial one. It is not dropped, and may win pixels in a later iteration.

Run exactly `iters` iterations, then **paint**: output pixel $i$ is the centre $c_k$ of its label $k = \ell_i$, with the labels of the last assign step and the centres of the last update step. No assign step follows the last update.

**Why these two steps.** Both work on the same cost, the total squared error of painting each pixel with its centre:

$$J = \sum_i \lVert x_i - c_k \rVert^2 \quad \text{with } k = \ell_i$$

With the centres fixed, the nearest centre is the best label for a pixel. With the labels fixed, the mean is the point with the smallest sum of squared distances to its pixels. So neither step can raise $J$, and as there are finitely many ways to label the pixels, the labels stop changing after some iteration. From then on nothing moves: stopping early at that point gives the same answer as running all `iters` iterations. Which palette you end with depends on the initial centres, so they are given here.

## Task

```python
def solve(image: np.ndarray, centers: np.ndarray, iters: int) -> np.ndarray
```

- `image` has shape `(H, W, 3)`, dtype `uint8`, $1 \le H, W \le 1024$.
- `centers` has shape `(K, 3)`, dtype `float64`, $1 \le K \le 256$: the initial centres. Their values are whole numbers in `[0, 255]`. They are often colours of the image, but need not be, and two of them may be equal.
- $1 \le$ `iters` $\le 10$, and $H \cdot W \cdot K \le 2.3 \cdot 10^7$.
- Return the painted image: shape `(H, W, 3)`, dtype `float64`, not rounded. Do all the arithmetic in `float64`.

## Judging

Every value must be within $10^{-6} \cdot \max(1, |v|)$ of the reference value $v$.

[Rounding](concept:float-precision) never decides a label in the tests, so any rearrangement of the formula above gives the same labels in `float64`. Centres that are exactly equally near a pixel always have whole-number coordinates, for which `float64` is exact: the smallest index wins. In every other case the nearest centre wins by more than $10^{-4}$ in squared distance, and rounding errors stay below $10^{-9}$.

## Example

```python
image = np.array([[[0, 0, 0], [20, 40, 0], [60, 120, 0], [100, 200, 0]]], np.uint8)   # 1 × 4 pixels
centers = np.array([[0, 0, 0], [20, 40, 0]], float)
solve(image, centers, 2)
# [[[10, 20, 0], [10, 20, 0], [80, 160, 0], [80, 160, 0]]]
```

Iteration 1: only pixel 0 is nearest to centre 0, so the labels are `[0, 1, 1, 1]` and the centres move to `(0, 0, 0)` and `(60, 120, 0)`.

Iteration 2: pixel 1 is now at squared distance `20² + 40² = 2000` from centre 0 and `40² + 80² = 8000` from centre 1, and joins centre 0. The labels are `[0, 0, 1, 1]` and the centres move to `(10, 20, 0)` and `(80, 160, 0)`, the colours of the output.

With `iters = 1` the answer would be `[[[0, 0, 0], [60, 120, 0], [60, 120, 0], [60, 120, 0]]]`: pixel 1 keeps the label of the last assign step, although centre 0 is now nearer.

## Note

- A Python loop over the pixels is far too slow: the tests reach a million pixels assigned ten times, and about $90\,000$ pixels against 256 centres. Compute the distances from all pixels to all centres at once, an `(N, K)` matrix.
- The memory limit is 1024 MB. [Broadcasting](concept:broadcasting) pixels against centres channel by channel builds an `(N, K, 3)` array of differences, up to 526 MB, and their squares take as much again; an `(N, K)` array takes a third of that. Expand the square first: none of its terms needs the third axis. In `float64` this form is accurate enough here, in `float32` it is not.
- For a centre without pixels, the mean is 0 divided by 0, which gives NaN. Raising the count to 1 hides the NaN, but sends the centre to black, `(0, 0, 0)`, where it takes dark pixels from the others.

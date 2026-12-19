---
title: K-Means Colour Quantisation
tier: 1
rating: 1200
tags: [segmentation, clustering, color]
similar: [color-histogram, otsu-threshold, box-iou]
skills: [kmeans, broadcasting]
gist: Lloyd's k-means on the RGB pixels of an image, from given centres for a fixed number of iterations; each pixel painted with the mean colour of its cluster.
composer: Fable 5.2
reviewer: Opus 5.5
tables: [centers]
samples: [0, 17]
tl_factor: 30
---
Look at the small picture below, on the left. Its 108 pixels have more than 100 different colours, yet you would describe it with three: tomato red, leaf green, soil brown. **K-means** finds such a short list, a **palette**, by itself. It looks for $K$ colours, each one the mean of the pixels that are nearer to it than to the others.

![Left: a picture. Middle: each of its pixels is a small dot, placed by its red value $R$ and its green value $G$ (all have the same blue value). They form three groups, and the large ringed dots $c_0, c_1, c_2$ are the centres k-means finds, one per group. Right: every pixel painted with the colour of its centre.](figure:palette)

Painting every pixel with its palette colour is **colour quantisation**: this is how a GIF gets down to 256 colours. It is also a simple segmentation, because it tells you which pixels belong together. *Otsu's Threshold* cuts a histogram of grey values in two; k-means cuts a cloud of colours into $K$ parts.

**Pixels are points.** A pixel has three numbers, R, G and B, so it is a point $x_i$ in a space with three axes. The image gives $N = H \cdot W$ such points. The palette is $K$ more points, the **centres** $c_0, \dots, c_{K-1}$. You are given their starting positions. Then you repeat two steps: **assign** (each pixel joins its nearest centre) and **update** (each centre moves to the mean of its pixels). Doing both once is one **iteration** of Lloyd's algorithm.

![One iteration on the same pixels, from poor starting centres: two on leaf pixels, one on a soil pixel, none on a tomato. Left: each pixel is joined to its nearest centre, by a line in the centre's colour. Middle: each centre moves from its old place (a small hollow dot) to the mean of its pixels. Right: the next assign step. Centre $c_0$ has moved towards the tomatoes, and now it wins almost all of them.](figure:two_steps)

**Step 1, assign.** Every pixel joins its nearest centre. Nearest means the smallest squared Euclidean distance, summed over the three channels. The index of that centre is the pixel's **label** $\ell_i$, and the pixels with the same label form a **cluster**:

$$\ell_i = \arg\min_k \lVert x_i - c_k \rVert^2$$

If several centres are equally near, the pixel joins the one with the **smallest index** $k$. For example, $(30, 0, 0)$ is at squared distance 100 from both $c_0 = (20, 0, 0)$ and $c_1 = (40, 0, 0)$, so it joins $c_0$.

**Step 2, update.** Every centre moves to the mean colour of the pixels that have just joined it. With $S_k$ the set of pixels whose label is $k$:

$$c_k = \frac{1}{|S_k|} \sum_{i \in S_k} x_i$$

**A centre without pixels stays where it is.** If no pixel joined $c_k$, there is nothing to average. Keep the centre at its current position, which need not be the one it started from. Do not drop it and do not move it: it may win pixels in a later iteration.

![Five pixels and two centres. Left: all five pixels join $c_0$, which moves to their mean. No pixel joins $c_1$, so it stays. Right: $c_0$ is now far from the pixel at the top, and $c_1$ wins it.](figure:empty_centre)

**Stop and paint.** Run exactly `iters` iterations. Then give each pixel the colour $c_k$ of its label $k = \ell_i$, with the labels of the last assign step and the centres of the last update step. Every pixel gets the mean colour of the cluster it ended in. Do not assign again after the last update.

**Why these two steps work.** Painting pixel $i$ with its centre makes an error. Add up the squared errors of all pixels:

$$J = \sum_i \lVert x_i - c_k \rVert^2 \quad \text{with } k = \ell_i$$

Neither step can make $J$ larger. When the centres are fixed, the nearest centre is the best label for a pixel. When the labels are fixed, the mean is the point with the smallest sum of squared distances to its pixels. There are only finitely many ways to label the pixels, so at some iteration the labels stop changing, and from then on nothing moves. If you stop early at that point, you get the same answer as with all `iters` iterations.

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

Rounding never decides a label in the tests, so the formula above and any rearrangement of it give the same labels in `float64`:

- When centres are exactly equally near a pixel, their coordinates are whole numbers, and `float64` computes such distances exactly. The tie is a real tie, and the smallest index wins.
- In every other case, the nearest centre beats the second nearest by more than $10^{-4}$ in squared distance, while rounding errors here stay below $10^{-9}$.

## Example

```python
image = np.array([[[0, 0, 0], [20, 40, 0], [60, 120, 0], [100, 200, 0]]], np.uint8)   # 1 × 4 pixels
centers = np.array([[0, 0, 0], [20, 40, 0]], float)
solve(image, centers, 2)
# [[[10, 20, 0], [10, 20, 0], [80, 160, 0], [80, 160, 0]]]
```

![The four colours lie on one line of RGB space, so left to right on the page is the position along that line: compare distances horizontally. Read each iteration from top to bottom: pixels join centres, then centres move. The squares show how the pixels are painted if you stop after this iteration.](figure:example_steps)

**Iteration 1.** Only pixel 0 is nearest to centre 0, so the labels are `[0, 1, 1, 1]`. The centres move to `(0, 0, 0)` and `(60, 120, 0)`.

**Iteration 2.** Pixel 1, `(20, 40, 0)`, is now at squared distance `20² + 40² = 2000` from centre 0 and `40² + 80² = 8000` from centre 1, so it changes sides. The labels are `[0, 0, 1, 1]`, and the centres move to `(10, 20, 0)` and `(80, 160, 0)`, the colours of the output.

With `iters = 1` the answer would be `[[[0, 0, 0], [60, 120, 0], [60, 120, 0], [60, 120, 0]]]`. Look at pixel 1 there: after the update, centre 0 is nearer to it, but it keeps the label of the last assign step.

## Note

- **Speed.** A Python loop over the pixels is far too slow: the tests reach a million pixels assigned ten times, and about 90 000 pixels against 256 centres. Compute the distances from all pixels to all centres at once, as an `(N, K)` matrix. *IoU of Two Box Sets* does the same for boxes.
- **Memory.** The limit is 1024 MB. If you broadcast pixels against centres, the differences form an `(N, K, 3)` array: 24 bytes per pixel and centre, 526 MB at the largest $H \cdot W \cdot K$, and their squares take as much again. One `(N, K)` array of `float64` is three times smaller, up to 175 MB, so keep no more than five of them alive at once.
- **Distances without the third axis.** The square expands into $\lVert x - c \rVert^2 = \lVert x \rVert^2 - 2 x \cdot c + \lVert c \rVert^2$. The middle term, for all pairs at once, is one matrix product. Look at what the other two depend on. Libraries compute pairwise distances this way, as much for speed as for memory.
- **Other ways that fit.** The time limit is generous (30 times the reference), so you can also take the pixels in blocks, or one centre at a time with a running minimum. But filling an `(N, K)` matrix one column per centre is 15 to 20 times slower than the matrix product with 256 centres, close to the limit.
- **Precision.** The expanded form subtracts large numbers that nearly cancel, so it is less accurate than the direct one. It can even come out slightly negative for a pixel that sits on a centre. In `float64` the error is far below the gaps of these tests. In `float32` it is not, and the sum of a cluster's values over a million pixels does not fit in the 24 bits of a `float32` either.
- **Empty clusters.** Dividing by a count of zero gives NaN. Raising the count to 1 avoids the NaN, but it sends the centre to black, `(0, 0, 0)`, without any warning, and there it starts to take dark pixels. Libraries usually move an empty centre onto some far pixel; here it stays, so that there is only one right answer.
- **The start matters.** K-means finds only a local minimum of $J$, and which one depends on the starting centres. That is why they are given here. In practice they are drawn at random with care (k-means++), often several times over.

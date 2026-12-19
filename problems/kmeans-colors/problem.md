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
A photo has tens of thousands of different colours, but a few are often enough to tell its regions apart. **K-means** finds such a palette of $K$ colours. Paint every pixel with its palette colour and you have **colour quantisation**, the way a GIF gets down to 256 colours. It is also a simple **segmentation**, a split of the image into regions.

![Each pixel on the left, such as $x_i$, is one point in the middle: red to the right, green up (blue is the same everywhere here). The points form three groups. K-means puts a **centre** (ring) in the middle of each, and every pixel is painted with the colour of its centre.](figure:pixels_as_points)

So pixel $i$ is a point $x_i$ with three coordinates, its red, green and blue, and the image is a cloud of $N = H \cdot W$ points. The palette is $K$ more points, the centres $c_0, \dots, c_{K-1}$. You are given where they start.

## One iteration, two steps

Look at four pixels (squares) and two centres (rings) over two iterations:

![A thin line joins each pixel to its centre. The dashed line is equally far from both centres: each pixel joins the centre on its own side. Then each centre moves (arrow) from its old place (dashed ring) to the middle of its pixels. In iteration 2, $x_1$ changes from $c_1$ to $c_0$, because $c_1$ has moved away.](figure:two_iterations)

**Assign.** Every pixel joins its nearest centre. Its **label** $\ell_i$ is the index of that centre, the $k$ that makes the distance smallest ($\arg\min$):

$$
\ell_i = \arg\min_k \lVert x_i - c_k \rVert^2
$$

Here $\lVert x_i - c_k \rVert^2$ is the squared distance: the squared differences in red, green and blue, added up.

**Update.** Every centre moves to the mean of the pixels that have just joined it. With $S_k$ the pixels whose label is $k$ (the **cluster** of $c_k$) and $|S_k|$ their number:

$$
c_k = \frac{1}{|S_k|} \sum_{i \in S_k} x_i
$$

## The rules that fix the answer

- **Tie**: when several centres are equally near, the pixel joins the one with the **smallest index** $k$.
- **Empty centre**: a centre that no pixel joined **stays where it is now**, which may not be where it started. It may win pixels later.
- **Length**: run exactly `iters` iterations, each one assign, then one update.
- **Paint**: output pixel $i$ is the centre $c_k$ with $k = \ell_i$. Use the labels of the **last assign** and the centres of the **last update**, with no new assign after it.

![No pixel joined $c_2$, so its mean would be 0 divided by 0. Left: it stays. Right: a common way around the division is to divide by 1 instead. Then $c_2$ becomes $(0, 0, 0)$, black, and in the next assign it takes a dark pixel from $c_0$.](figure:empty_centre)

## Task

```python
def solve(image: np.ndarray, centers: np.ndarray, iters: int) -> np.ndarray
```

- `image` has shape `(H, W, 3)`, dtype `uint8`, $1 \le H, W \le 1024$.
- `centers` has shape `(K, 3)`, dtype `float64`, $1 \le K \le 256$: the initial centres. Their values are whole numbers in `[0, 255]`. They need not be colours of the image, and two of them may be equal.
- $1 \le$ `iters` $\le 10$, and $H \cdot W \cdot K \le 2.3 \cdot 10^7$.
- Return the painted image: shape `(H, W, 3)`, dtype `float64`, not rounded. Do all the arithmetic in `float64`.

## Judging

Every value must be within $10^{-6} \cdot \max(1, |v|)$ of the reference value $v$.

In `float64`, rounding never decides a label in the tests: a tie is an exact tie, and otherwise the nearest centre wins by more than $10^{-4}$ in squared distance. So any rearrangement of the distance formula gives the same labels.

## Example

```python
image = np.array([[[0, 0, 0], [20, 40, 0], [60, 120, 0], [100, 200, 0]]], np.uint8)   # 1 × 4 pixels
centers = np.array([[0, 0, 0], [20, 40, 0]], float)
solve(image, centers, 2)
# [[[10, 20, 0], [10, 20, 0], [80, 160, 0], [80, 160, 0]]]
```

These are the pixels and centres of the four panels above. In iteration 1 the labels are `[0, 1, 1, 1]`. In iteration 2, $x_1$ is at squared distance $20^2 + 40^2 = 2000$ from $c_0$ and $40^2 + 80^2 = 8000$ from $c_1$, so it changes sides: the labels are `[0, 0, 1, 1]`, and the new centres are the colours of the output.

With `iters = 1` the answer would be `[[[0, 0, 0], [60, 120, 0], [60, 120, 0], [60, 120, 0]]]`: $x_1$ keeps the label of the last assign, although $c_0$ is nearer by then.

## Note

- **Speed.** The tests reach a million pixels assigned ten times, and about 90 000 pixels against 256 centres: far too many for a Python loop over the pixels. Compute all distances at once, an `(N, K)` matrix, as *IoU of Two Box Sets* does for pairs of boxes.
- **Memory.** The limit is 1024 MB. Broadcasting pixels against centres builds an `(N, K, 3)` array of up to 526 MB, and its squares take as much again. An `(N, K)` array takes up to 175 MB.
- **No third axis.** Expand the square: $\lVert x - c \rVert^2 = \lVert x \rVert^2 - 2\, x \cdot c + \lVert c \rVert^2$. The middle term, for all pairs at once, is one matrix product. Look at what each of the other two depends on. Stay in `float64`: the large terms nearly cancel, and `float32` loses the digits that decide a label.
- **Other ways.** The time limit is 30 times the reference's time, so the pixels in blocks, or one centre at a time with a running minimum, can pass too.
- **Why it settles.** Each step can only lower the total squared error of painting each pixel with its centre, or leave it as it is. So at some point the labels stop changing, and from then on nothing moves: you may stop early there. Where it settles depends on the starting centres, so libraries choose them with care (k-means++) and try several times.

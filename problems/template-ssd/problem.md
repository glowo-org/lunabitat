---
title: Template Matching by SSD
tier: 1
rating: 1300
tags: [matching, correlation, fft]
similar: [conv2d-same, rectangle-sums]
skills: [template-matching, convolution-theorem, integral-image]
gist: Sum of squared differences between a template and the image at every valid position.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-6
samples: [0, 6]
---
You have a small picture of something, say a button on a screen or the corner of a printed form, and you want to find it in a large image. Put the small picture on the image, compare the two pixel by pixel, and write down how different they are. Then move it by one pixel and compare again. The place with the smallest difference is the most likely one. This is **template matching**, and the small picture is the **template**.

**One place, one score.** At each place, the template covers a part of the image exactly as large as itself. Call this part the **window**. Subtract the template from the window, square each difference, and add the squares. This is the **sum of squared differences**, or SSD.

![A 5×7 image, with row and column numbers, and a 2×3 template (blue) tried at two places. At the orange place the pixels disagree, and the score is 32. At the green place they almost agree, and the score is 2.](figure:two_places)

A square is never negative, so a pixel that is too bright cannot cancel one that is too dark. A score of 0 means that the window is an exact copy of the template. A larger score means a worse match.

Name each place by the pixel $(y, x)$ under the top-left pixel of the template: row $y$, column $x$. The orange window is at $(0, 1)$ and the green one at $(2, 3)$. With $I$ the image and $T$ the template, of $h$ rows and $w$ columns, the score is

$$
\mathrm{ssd}[y, x] = \sum_{i < h,\ j < w} \left(I[y + i, x + j] - T[i, j]\right)^2
$$

where $i$ and $j$ count the rows and columns of the template from 0.

**Where the template fits.** Use only the places where the whole template lies inside the image. These are the **valid** positions. The image is never padded. If it has $H$ rows, the last valid row for the top-left pixel is $H - h$. Counting from row 0, that makes $H - h + 1$ rows. In the same way, with $W$ columns in the image, there are $W - w + 1$ valid columns.

![Left: the template's top-left pixel (dot) can stand on any blue pixel. The blue frame is the last valid place; the dashed red one sticks out, so it gets no score. Right: the output, with $5 - 2 + 1 = 4$ rows and $7 - 3 + 1 = 5$ columns. The two places of the first figure keep their colours.](figure:where_it_fits)

So the output is a map of scores, one for each valid position. The best match is where the map is lowest: here, the 2 at row 2, column 3.

## Task

```python
def solve(image: np.ndarray, template: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, `template` has shape `(h, w)` with $1 \le h \le H \le 512$, $1 \le w \le W \le 512$, values in $[0, 1]$.
- Return an `(H − h + 1, W − w + 1)` array whose entry `[y, x]` is $\mathrm{ssd}[y, x]$.

## Example

```python
image = np.array([[0, 1, 2], [3, 4, 5]], float)
template = np.array([[4, 5]], float)
solve(image, template)  # [[32, 18], [2, 0]]
```

The template fits at two rows and two columns. At $(0, 0)$ the window is $[0, 1]$: both differences are $-4$, and the score is $16 + 16 = 32$. At $(1, 1)$ the window is $[4, 5]$, an exact copy, and the score is 0. (The example and the figures use whole numbers because they are easier to read. The formula is the same for values in $[0, 1]$.)

## Note

Computing each window on its own is slow. A 256×256 template has about 66,000 valid positions in a 512×512 image, and each position needs 65,536 squares: more than four billion in total.

Expand the square instead. At every position, with each sum taken over the window,

$$
\sum (I - T)^2 = \sum I^2 - 2 \sum I \cdot T + \sum T^2
$$

![The green place again, with $I$ for the pixels of its window. Under each grid is its sum, and the three sums give the same score: $76 - 2 \times 71 + 68 = 2$.](figure:three_sums)

Look at what each sum does when the template moves:

- $\sum I^2$ adds the squared image over a rectangle. It is a box sum, and an integral image gives it quickly, as in *Rectangle Sums*.
- $\sum I \cdot T$ is a cross-correlation: multiply the template with the window and add, at every position, as in *Same-Size 2D Convolution*. The FFT computes it for all positions at once.
- $\sum T^2$ does not depend on the position: it is a constant.

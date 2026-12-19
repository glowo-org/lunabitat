---
title: Blur Detection by Laplacian Variance
tier: 1
rating: 1000
tags: [quality, filtering, edges]
similar: [sobel-magnitude, conv2d-same]
skills: [focus-measure, laplacian, shifted-slices]
gist: Variance of the Laplacian of each image of a batch, as a focus measure.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-6
samples: [0, 6]
---
Is this photo in focus? Autofocus asks this while the lens turns, and so does a program that throws away the blurry frames of a video.

![One row of an image whose rows are all the same, with an edge in the middle: sharp, then blurred by averaging each pixel with its left and right neighbours. Below: its brightness as a line, and the responses of the Laplacian, defined next.](figure:edge_blurred)

Look at the brightness lines: blur turns a jump into a climb. So we want one number per image, large for sudden changes and small for slow ones.

**The Laplacian** compares a pixel with its four neighbours:

$$
\text{response} = \text{up} + \text{down} + \text{left} + \text{right} - 4 \cdot \text{centre}
$$

This is the 3×3 kernel `[[0, 1, 0], [1, -4, 1], [0, 1, 0]]` centred on the pixel: multiply each number by the pixel under it, and add up.

![The kernel in three places: it reads the five pixels inside the purple line.](figure:three_places)

On a flat area and on an even slope, the neighbours balance around the centre and the response is 0. Beside a jump, one neighbour is far brighter and nothing balances it. So the Laplacian answers only where the slope changes.

**Interior pixels only.** A pixel on the border of the image lacks a neighbour, so it gets no response. Use rows $1, \dots, H-2$ and columns $1, \dots, W-2$, without padding.

**Why the variance.** Go back to the first figure. The rows are all the same, so up and down equal the centre, and the response is $\text{left} + \text{right} - 2 \cdot \text{centre}$. It is positive on the dark side of the edge and negative on the bright side. These cancel: the mean is 0 in all three images and says nothing about focus. What blur shrinks is the spread of the responses, and the **variance** measures it.

Use the **population variance**: divide by the count $n$, not by $n - 1$. For the responses $r_1, \dots, r_n$ of one image, with mean $\bar r$:

$$
\text{variance} = \frac{1}{n} \sum_{k=1}^{n} (r_k - \bar r)^2
$$

The sharp row has 8 pixels, so $n = 6$ responses: $0, 0, 0.9, -0.9, 0, 0$. The variance is $(0.9^2 + 0.9^2) / 6 = 0.27$; dividing by 5 would give 0.324. A 3×3 image has only one response, so its variance is 0.

## Task

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` has shape `(B, H, W)`: $B$ grey images, values in $[0, 1]$, $1 \le B \le 50$, $3 \le H, W \le 1024$.
- Return a `(B,)` array: the Laplacian variance of each image.

## Example

```python
flat = np.full((5, 5), 0.5)
checker = (np.indices((5, 5)).sum(0) % 2).astype(float)
solve(np.stack([flat, checker]))
# [0, 15.802…]: the responses are ±4, five of one sign and four of the other
```

![`checker` and its responses. Only the 9 interior pixels (purple) get one.](figure:example_checker)

The middle pixel is 0 and its four neighbours are 1, so its response is $4 - 4 \cdot 0 = 4$. The mean of the nine responses is $(5 \cdot 4 - 4 \cdot 4) / 9 = 4/9$, not 0 this time, so do not forget to subtract it: without that you get 16.

## Note

The up, down, left and right neighbours of all interior pixels are four shifted slices of the image: no loops.

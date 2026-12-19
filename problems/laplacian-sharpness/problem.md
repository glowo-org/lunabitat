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
Is this photo in focus? Autofocus asks this question while the lens moves. A program that sorts your photos asks the same question, so that it can throw away the blurry ones. Both want one number per image: large when it is sharp, small when it is blurry.

**Look at one edge.** On the left, dark changes to bright from one pixel to the next. On the right is the same edge after a blur, and the change is spread over several pixels.

![One row of pixels across an edge; the rows above and below are the same. Under each pixel is its response to the Laplacian. The two end pixels have none, because a neighbour is missing.](figure:one_edge)

The **Laplacian** is a small filter that compares each pixel with its neighbours. At the sharp edge its **response** is a large positive number on the dark side and a large negative one on the bright side. At the blurred edge, the responses are three times smaller.

So a sharp image has some responses far from 0, and in a blurry image they all stay close to 0. The **variance** measures this spread: for the six responses in the figure it is $0.12$ on the left and about $0.013$ on the right. The mean does not help here: the plus and the minus cancel, so it is 0 for both edges.

**The response.** Add the four neighbours of a pixel, and take away the pixel itself four times:

$$
r = \text{up} + \text{down} + \text{left} + \text{right} - 4 \cdot \text{centre}
$$

The same thing as a 3×3 kernel, the **Laplacian kernel**, with its $-4$ placed on the pixel:

$$
\begin{bmatrix} 0 & 1 & 0 \\ 1 & -4 & 1 \\ 0 & 1 & 0 \end{bmatrix}
$$

The response is 0 when the pixel is equal to the mean of its four neighbours.

![The kernel at three places, with the response under each. The four neighbours (blue) are added, the centre (orange) is taken away four times, and the corners do not count.](figure:three_places)

A flat place gives 0. An even slope gives 0 too: the left neighbour is darker by as much as the right one is brighter. Beside a jump, one neighbour is much brighter and no neighbour is darker, so the response is not 0: $0.2 + 0.2 + 0.2 + 0.8 - 4 \cdot 0.2 = 0.6$.

**Interior pixels only.** A pixel on the border of the image has a neighbour missing. Do not pad the image: use only the **interior** pixels, rows $1, \dots, H-2$ and columns $1, \dots, W-2$. That gives $N = (H-2)(W-2)$ responses $r_1, \dots, r_N$ for each image.

**Which variance.** For each image, return the **population variance** of its responses, which divides by the count $N$, not by $N - 1$:

$$
\frac{1}{N} \sum_{k=1}^{N} (r_k - \bar r)^2, \qquad \bar r = \frac{1}{N} \sum_{k=1}^{N} r_k
$$

A 3×3 image has a single response, so its variance is 0.

## Task

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` has shape `(B, H, W)`, values in $[0, 1]$, $1 \le B \le 50$, $3 \le H, W \le 1024$.
- Return a `(B,)` array: the Laplacian variance of each image.

## Example

```python
flat = np.full((5, 5), 0.5)
checker = (np.indices((5, 5)).sum(0) % 2).astype(float)
solve(np.stack([flat, checker]))   # [0, 15.802…]
```

Every response of `flat` is 0, so its variance is 0. The second image, `checker`, changes at every pixel:

![Left, `checker`, with its interior pixels in the box. Right, their responses: five are $+4$ and four are $-4$.](figure:interior_of_example)

The mean response is $\bar r = (5 \cdot 4 - 4 \cdot 4)/9 = 4/9$, not 0. Every $r_k^2$ is 16, and the variance is the mean of the squares minus the square of the mean: $16 - (4/9)^2 = 15.802\ldots$

## Note

You need no loops. All the "up" neighbours of the interior pixels together are one slice of the image, shifted by one row, and the other three directions work the same way. The four slices have the same shape as the interior, so you can combine all five directly, for the whole batch at once.

The number also depends on the scene: a sharp photo of a plain wall has few edges and scores low. So compare photos of the same scene, as autofocus does.

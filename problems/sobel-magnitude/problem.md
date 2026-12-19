---
title: Sobel Gradient Magnitude
tier: 1
rating: 900
tags: [filtering, edges, gradient]
similar: [conv2d-same]
skills: [image-gradient, cross-correlation, border-handling]
gist: Sobel gradient magnitude with replicate padding.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-6
samples: [0, 8]
---
An edge is where brightness changes quickly: the outline of a cup, a line on a road. The **Sobel** operator gives every pixel one number: 0 where the image is flat, large on an edge. OpenCV's Canny edge detector starts from it.

**One kernel at one pixel.** A **kernel** is a small grid of weights. Lay it over the image with its centre on a pixel, multiply each weight by the pixel under it, and add the nine products.

![The kernel $G_x$ lies on the nine pixels in the purple box. Each product sits where its pixel was. Their sum, 16, is the answer for the pixel in the middle of the box.](figure:one_pixel)

Sobel uses two kernels:

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

$G_x$ computes "right minus left": how fast the brightness changes as you move right, its derivative. It uses three rows, not one, so that noise matters less. $G_y$ computes "below minus above" in the same way.

Call the two sums at a pixel $g_x$ and $g_y$. This is **cross-correlation**, as in *Same-Size 2D Convolution*: the kernel is not flipped. Do not divide the sums by anything.

**Each kernel sees its own edges.** Look at the bright square below. The purple window on its left side lies on a vertical edge: its right column is bright and its left column dark, so $g_x = 1 + 2 + 1 = 4$. Its top and bottom rows are equal, so $g_y = 0$. On the top side, a horizontal edge, $g_x = 0$ and $g_y = 4$. The sign says which side is brighter.

![A bright square (1) on a dark background (0), and the answers of the two kernels: orange is positive, blue negative. The small boxes mark the answers for the two windows drawn on the image.](figure:two_kernels)

**One length.** A step $g_x$ to the right and a step $g_y$ down make one arrow, the **gradient**. Its length is the **gradient magnitude**:

$$
\sqrt{g_x^2 + g_y^2}
$$

![Left: the pixel of the first figure, where $G_y$ gives $(2 + 8 + 7) - (1 + 2 + 2) = 12$. The length is $\sqrt{16^2 + 12^2} = 20$. Right: the signs are gone, and all four sides of the square light up.](figure:one_length)

**At the border.** On a border pixel, part of the kernel lies outside the image. Each missing pixel takes the value of the **nearest border pixel**, not 0: **replicate padding**.

![The pale ring holds the copies. For the corner pixel 7, the kernel covers four pixels of the image and five copies.](figure:replicate)

## Task

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, real values, $1 \le H, W \le 1024$.
- Return the `(H, W)` gradient magnitude.

## Example

```python
image = np.array([[0, 0, 1, 1]] * 3, float)
solve(image)  # [[0, 4, 4, 0]] * 3
```

All rows are equal, so $g_y = 0$. In the last column, the right neighbour is a copy of that column itself. So left and right are both 1, and $g_x = (1 + 2 + 1) - (1 + 2 + 1) = 0$.

## Note

- Why replicate padding? Try zero padding on a uniformly bright image and look at what happens along the border.
- Cutting out a 3×3 window at each of a million pixels is too slow. Can you apply one weight of the kernel to the whole image at once?

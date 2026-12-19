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
Look at the outline of an object in a photo. When you cross it, the brightness changes quickly from one pixel to the next: that is an **edge**. Many vision methods start by finding edges. To find edges with numbers, ask two questions at every pixel: how much does the brightness change from left to right, and how much from top to bottom?

The **Sobel** operator answers each question with a small table of weights, a **kernel**:

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

**What the kernels measure.** Look at the first row of $G_x$: it gives the pixel on the right minus the pixel on the left. The three rows do the same and the results are added, so noise in one pixel matters less. The middle row counts twice, because it is the closest to the pixel. $G_y$ does the same from top to bottom: the row below minus the row above. So $G_x$ estimates the derivative of the brightness in $x$ (to the right), and $G_y$ the derivative in $y$ (down).

The estimate comes out 8 times too large: when the brightness grows by 1 per pixel to the right, $G_x$ gives $2 + 4 + 2 = 8$. Keep it like that, and do not divide by 8.

**One pixel at a time.** Put the centre of the kernel on a pixel. Multiply each of the nine weights by the pixel under it, and add the nine products.

![The $3 \times 3$ window (purple) around the centre pixel of a small image. Multiply it by each kernel, cell by cell, then add: $G_x$ gives 24 and $G_y$ gives 10. The brightness grows faster to the right than downwards.](figure:kernel_on_window)

Do this at every pixel. Let $I$ be the image and $I[y, x]$ = `image[y, x]`, where $x$ is the column and $y$ is the row. Then

$$
g_x[y, x] = \sum_{d_y=0}^{2} \sum_{d_x=0}^{2} G_x[d_y, d_x] \cdot I[y + d_y - 1,\ x + d_x - 1]
$$

and $g_y$ is the same sum with $G_y$. This is **cross-correlation**, as in *Same-Size 2D Convolution*: the kernel stays as written, and you do not flip it. Near the border, some of these pixels are outside the image; the last part says what to use there.

**From two numbers to one.** A vertical edge changes the brightness from left to right, so $G_x$ responds and $G_y$ gives 0. At a horizontal edge, $G_y$ responds and $G_x$ gives 0. At a slanted edge, both respond. Put the two numbers together as an arrow, $g_x$ to the right and $g_y$ down: this is the **gradient** $(g_x, g_y)$.

![Dark pixels are 0, bright pixels are 1. Blue is $g_x$, orange is $g_y$. The gradient points to the bright side; on the slanted edge it is the green arrow, made of both parts.](figure:which_kernel_answers)

The length of the arrow says how strong the edge is. This is the **gradient magnitude**, and it is what you return:

$$
\sqrt{g_x^2 + g_y^2}
$$

For the window with $g_x = 24$ and $g_y = 10$, it is $\sqrt{576 + 100} = 26$.

**At the border.** The window of a border pixel reaches outside the image. Each missing pixel takes the value of the **nearest border pixel**, not 0. This is **replicate padding**.

![A $3 \times 4$ image (solid frame) and the values copied around it (gray). Each side is copied straight outwards, and each corner pixel also fills the corner beyond it. The window of pixel $(0, 0)$ (dashed) uses five copies.](figure:copied_border)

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

The edge lies between columns 1 and 2, so the windows of both columns see it: $g_x = 1 + 2 + 1 = 4$. The rows are all equal, so $g_y = 0$. At columns 0 and 3 the window sees only one value, copies included, and the answer is 0.

## Note

Why replicate padding? Try zero padding on a uniformly bright image and look at what happens along the border.

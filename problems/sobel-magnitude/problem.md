---
title: Sobel Gradient Magnitude
subject: cv
rating: 900
tags: [filtering, edges, gradient]
similar: [conv2d-same]
skills: [image-gradient, cross-correlation, border-handling]
assumes: [cross-correlation]
gist: Sobel gradient magnitude with replicate padding.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-6
samples: [0, 8]
---
Edges are where brightness changes quickly, and many vision methods start by finding them. The **Sobel** operator measures the change around each pixel with two $3 \times 3$ [kernels](concept:cross-correlation):

$$
G_x = \begin{bmatrix} -1 & 0 & 1 \\ -2 & 0 & 2 \\ -1 & 0 & 1 \end{bmatrix} \qquad G_y = \begin{bmatrix} -1 & -2 & -1 \\ 0 & 0 & 0 \\ 1 & 2 & 1 \end{bmatrix}
$$

At each pixel, $G_x$ gives $g_x$, the right side minus the left, and $G_y$ gives $g_y$, the row below minus the row above. Each alone misses some edges: $g_x$ is 0 on a horizontal edge, $g_y$ on a vertical one. The **gradient magnitude** joins them into one number, how strong the edge is, whichever way it runs:

$$
\sqrt{g_x^2 + g_y^2}
$$

![Three edges between dark (0) and bright (1), measured at the centre pixel: $g_x$ in blue, $g_y$ in orange. On the slanted edge each alone gives 3; together (green) they give 4.2.](figure:which_kernel_answers)

Apply each kernel as **cross-correlation** (no flipping, as in `conv2d-same`), but pixels outside the image take the value of the **nearest border pixel** (replicate padding), not 0.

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

## Note

Why replicate padding? Try zero padding on a uniformly bright image and look at what happens along the border.

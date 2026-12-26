---
title: Harris Corner Response
subject: cv
rating: 1500
tags: [features, corners, gradient]
similar: [sobel-magnitude, box-filter]
skills: [corner-detection, image-gradients]
assumes: [image-gradients]
gist: Harris corner response map from Sobel gradients summed over 3x3 windows.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-6
samples: [0, 6]
---
A corner is a spot where the image changes strongly in **two** directions; at an edge it changes in only one. The **Harris detector** tells them apart with one number per pixel, $R$. One pixel, with its one gradient, cannot show the difference; a small window around it can.

1. Compute the [gradients](concept:image-gradients) $I_x$ and $I_y$ exactly as in *Sobel Gradient Magnitude*: cross-correlation, replicate padding, the kernel with rows $(-1, 0, 1)$, $(-2, 0, 2)$, $(-1, 0, 1)$ for $I_x$ and its transpose for $I_y$.
2. Sum $I_x^2$, $I_y^2$ and $I_x \cdot I_y$ over the $3 \times 3$ window around each pixel; window positions outside the image contribute 0. Call the sums $S_{xx}$, $S_{yy}$, $S_{xy}$.
3. The response is

$$
R = S_{xx} \cdot S_{yy} - S_{xy}^2 - k \cdot (S_{xx} + S_{yy})^2
$$

![The gradients in three windows (purple), and $R$ for $k = 0.05$. The edge and the corner have almost the same $S_{xx}$ and $S_{yy}$, but only the corner's arrows differ in direction.](figure:flat_edge_corner)

The sums are the entries of the window's [structure tensor](concept:structure-tensor). Its determinant, $S_{xx} \cdot S_{yy} - S_{xy}^2$, is 0 when all gradients lie along one line, large when they are strong in two directions. Its trace, $S_{xx} + S_{yy}$, adds up the change in all directions; the term with $k$ pushes edges below 0.

So corners give large positive $R$, edges negative $R$, flat regions $R \approx 0$. Without the window sum, the determinant would be exactly 0 at every pixel.

## Task

```python
def solve(image: np.ndarray, k: float) -> np.ndarray
```

- `image` has shape `(H, W)`, values in $[0, 1]$, $1 \le H, W \le 1024$; $0.04 \le k \le 0.06$.
- Return the `(H, W)` response $R$.

## Example

```python
image = np.zeros((7, 7)); image[3:, 3:] = 1.0     # one corner at (3, 3)
R = solve(image, 0.05)
np.unravel_index(R.argmax(), R.shape)             # near (3, 3)
```

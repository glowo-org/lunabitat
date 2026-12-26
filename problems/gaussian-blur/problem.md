---
title: Separable Gaussian Blur
subject: cv
rating: 1100
tags: [filtering, gaussian, separable]
similar: [gaussian-kernel, conv2d-same]
skills: [gaussian-blur, separable-filters, boundary-handling]
assumes: [boundary-handling]
after_ac: [separable-filters]
gist: Gaussian blur as two 1D passes with radius ceil(3σ) and reflect-101 borders.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-6
samples: [0, 7]
---
Blur an image with a Gaussian of standard deviation $\sigma$, the way real libraries do it: as **two 1D passes**, first along rows, then along the columns of that result. Each weight of the 2D Gaussian is the product of two 1D weights, so the output is the same as with the full 2D kernel, at a small part of the cost.

- Radius $r = \lceil 3\sigma \rceil$, so the 1D kernel has $2r + 1$ taps: $k[i] = \exp\!\left(-(i - r)^2 / (2\sigma^2)\right)$, normalised to sum to 1.
- [Borders](concept:boundary-handling) use **reflect** padding without repeating the edge pixel (`dcba|abcd|dcba`… is wrong; `dcb|abcd|cba` is right). This is numpy's `mode="reflect"` and OpenCV's default `BORDER_REFLECT_101`.

![The Example below: the first pass spreads the 1 along its row (blue), the second spreads each of those values along its column (one is orange). The ends of the row are 0.0005, not 0.0003: the border reflects the 1, so it counts twice there ($2 \cdot 0.00026$).](figure:two_passes)

## Task

```python
def solve(image: np.ndarray, sigma: float) -> np.ndarray
```

- `image` has shape `(H, W)`, real values; $0.3 \le \sigma \le 10$; $\lceil 3\sigma \rceil < \min(H, W)$ and $H, W \le 1024$.
- Return the `(H, W)` blurred image.

## Example

```python
image = np.zeros((5, 5)); image[2, 2] = 1.0
out = solve(image, 0.5)            # r = 2, 1D kernel ≈ [0.0003, 0.1065, 0.7866, 0.1065, 0.0003]
out[2]                             # ≈ [0.0004, 0.0837, 0.6187, 0.0837, 0.0004]
```

## Note

A full 2D convolution with a $(2r+1)^2$ kernel costs $(2r+1)^2$ multiply-adds per pixel; two 1D passes cost $2(2r+1)$. For $\sigma = 10$ that is 3721 against 122: the 2D version will not fit in the time limit.

Not every kernel splits like this. One that does is called a [separable filter](concept:separable-filters).

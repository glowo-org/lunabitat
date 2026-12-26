---
title: Box Filter in Linear Time
subject: bits-and-bobs
rating: 1000
tags: [filtering, integral-image, prefix-sums]
similar: [conv2d-same]
skills: [integral-images, local-statistics]
assumes: [integral-images]
after_ac: [local-statistics]
gist: Mean filter of any radius in O(HW), averaging only the part of each window inside the image.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-6
samples: [0, 8]
---
A **box filter** replaces each pixel by the mean of the $(2r+1) \times (2r+1)$ window around it. Summing every window directly costs $O(H \cdot W \cdot r^2)$, far too slow for large $r$. One table of sums, the [integral image](concept:integral-images), gives the sum of any rectangle in $O(1)$, so the whole filter runs in $O(H \cdot W)$, whatever $r$ is. The same trick powers the Viola–Jones face detector.

Near the border, the window is cut by the image edge and the mean is taken **only over the pixels inside the image**.

![Two windows with $r = 1$. The blue one is whole. The orange one is cut at the corner: its mean divides by 4, not by 9.](figure:two_windows)

## Task

```python
def solve(image: np.ndarray, r: int) -> np.ndarray
```

- `image` has shape `(H, W)`, values in $[0, 1]$ (small whole numbers in the Example), $1 \le H, W \le 2000$; $0 \le r \le 200$.
- Return the `(H, W)` filtered image.

## Example

```python
image = np.array([[1, 2, 3], [4, 5, 6]], float)
solve(image, 1)  # [[3, 3.5, 4], [3, 3.5, 4]]
```

## Note

Give the table an extra first row and column of zeros, or the windows that touch the top or left edge come out wrong. A Python loop over all pixels is too slow for the largest images, even with the table.

The mean is the simplest of the [local statistics](concept:local-statistics).

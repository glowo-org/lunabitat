---
title: Median Filter
subject: cv
rating: 1200
tags: [filtering, nonlinear, denoising]
similar: [box-filter]
skills: [median-and-bilateral-filters, boundary-handling, sliding-window-views]
assumes: [boundary-handling]
after_ac: [sliding-window-views]
gist: Median filter of radius 1 or 2 with replicate padding.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-9
samples: [0, 8]
---
A mean filter smears salt-and-pepper noise (single white or black pixels) around; a **median** filter removes it while keeping edges sharp. It takes the middle value of each window, and a single extreme pixel lands at one end of the sorted values, never in the middle.

![One salt pixel (245) beside an edge, $r = 1$. The mean spreads it and blurs the edge; the median removes it and keeps the edge.](figure:one_salt_pixel)

Replace every pixel by the median of the $(2r+1) \times (2r+1)$ window around it. Pixels outside the image take the value of the nearest border pixel ([replicate padding](concept:boundary-handling)). The window always has an odd number of values, so the median is one of them.

## Task

```python
def solve(image: np.ndarray, r: int) -> np.ndarray
```

- `image` has shape `(H, W)`, real values, $1 \le H, W \le 1024$; $r \in \{1, 2\}$.
- Return the `(H, W)` filtered image.

## Example

```python
image = np.array([[1, 1, 1], [1, 9, 1], [1, 1, 1]], float)
solve(image, 1)  # all ones: the outlier is gone
```

## Note

Calling `np.median` once per pixel is far too slow for a 1024×1024 image. All the [sliding windows](concept:sliding-window-views) can be read at once.

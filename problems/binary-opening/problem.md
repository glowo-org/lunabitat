---
title: Binary Opening
subject: bits-and-bobs
rating: 1200
tags: [morphology, separable]
similar: [box-filter, median-filter]
skills: [morphological-operations, separable-filters]
after_ac: [separable-filters]
gist: Open a binary mask (erosion then dilation) with a square element, ignoring positions outside the image.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
tl_min: 0.05
tl_factor: 14
samples: [0, 7]
---
Morphological **opening** cleans a binary mask: it removes specks and thin parts, everything that cannot hold a small square, and keeps the rest. An **erosion** shrinks every shape, so these parts vanish; a **dilation** then grows back what is left. Both look at the same window around each pixel, a $(2r+1) \times (2r+1)$ square (the structuring element).

- **Erosion**: a pixel is 1 if *every* pixel of its window is 1.
- **Dilation**: a pixel is 1 if *any* pixel of its window is 1.

In both, window positions outside the image are **ignored**: they never make a pixel 0 in the erosion, or 1 in the dilation. So with $r = 1$, a strip 2 pixels thick survives along the border, but not in the middle of the image.

![The Example below, $r = 1$. The square fits in one place only (purple), so the erosion leaves one pixel. The block grows back from it, the tail (dashed) does not.](figure:three_steps)

## Task

```python
def solve(mask: np.ndarray, r: int) -> np.ndarray
```

- `mask` has shape `(H, W)`, dtype `bool`, $1 \le H, W \le 1024$; $0 \le r \le 24$.
- Return the opened `(H, W)` boolean mask.

## Example

```python
mask = np.array([[0, 0, 0, 0, 0],
                 [0, 1, 1, 1, 0],
                 [0, 1, 1, 1, 0],
                 [0, 1, 1, 1, 1],
                 [0, 0, 0, 0, 1]], bool)
solve(mask, 1)   # the 3×3 block survives, the 1-pixel tail on the right does not
```

## Note

Padding with zeros before the erosion gives a wrong answer: the strip along the border then vanishes too.

Reading the whole square at every pixel is too slow for a large $r$. A minimum or a maximum over a square can be split, as in a [separable filter](concept:separable-filters).

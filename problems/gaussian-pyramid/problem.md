---
title: Gaussian Pyramid
subject: signals
rating: 1100
tags: [multiscale, filtering, resampling]
similar: [gaussian-blur, nearest-resize]
skills: [anti-aliased-downsampling, image-pyramids, separable-filters, boundary-handling]
assumes: [separable-filters, boundary-handling]
gist: Reduce an image several levels with the 5-tap blur and 2x subsampling (pyrDown).
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-9
samples: [0, 7]
---
Many algorithms (feature detection, optical flow, blending) look at an image at several scales. The **Gaussian pyramid** builds them by repeatedly blurring and halving. The blur has to come first: halve without it, and fine stripes turn into coarse ones that are not there (**aliasing**).

![Halved without the blur, the stripes come out coarser and even lean the other way. Blurred first, stripes too fine for the small image fade to gray.](figure:halved)

One level of reduction:

1. Blur with the [separable](concept:separable-filters) 5-tap kernel `[1, 4, 6, 4, 1] / 16`, first along rows, then along columns, with [**reflect** padding](concept:boundary-handling) without repeating the edge (`np.pad(…, mode="reflect")`, OpenCV's `BORDER_REFLECT_101`).
2. Keep the pixels with even row and even column indices: `blurred[::2, ::2]`.

Apply it `levels` times and return the final image. (This matches OpenCV's `pyrDown`.)

## Task

```python
def solve(image: np.ndarray, levels: int) -> np.ndarray
```

- `image` has shape `(H, W)`, real values; $1 \le \texttt{levels} \le 6$; every image being reduced is at least 3 pixels on each side; $H, W \le 2048$.
- Return the image after `levels` reductions, of shape `(ceil(H / 2^levels), ceil(W / 2^levels))` (rounding up at every level).

## Example

```python
image = np.zeros((5, 5)); image[2, 2] = 256.0
solve(image, 1)
# [[ 4, 12,  4],
#  [12, 36, 12],
#  [ 4, 12,  4]]
```

The centre is $256 \cdot (6/16)^2$. The corners are 4 rather than 1: with reflect padding, the kernel meets the spike twice along the row and twice along the column.

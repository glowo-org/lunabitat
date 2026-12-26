---
title: Colour Histogram
subject: cv
rating: 800
tags: [color, histogram, vectorization]
skills: [histograms-and-tone-curves, grouped-reductions]
after_ac: [grouped-reductions]
gist: Per-channel histogram of a uint8 RGB image with a given number of bins that need not divide 256.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
samples: [0, 7]
---
A **colour histogram** describes an image by counting: which values occur in each channel, and how often, no matter where. It is one of the oldest image descriptors: crude, but enough to find similar photos or track an object by its colours.

Split each of the three channels into `bins` equal ranges and count the pixels in each. A value `v` (0–255) falls into bin `v * bins // 256`.

![Two pictures of the same 25 pixels, counted with 4 bins. Each pixel adds one square of its colour to each histogram, wherever it lies, so both pictures have the same three histograms.](figure:same_counts)

## Task

```python
def solve(image: np.ndarray, bins: int) -> np.ndarray
```

- `image` has shape `(H, W, 3)`, dtype `uint8`, $1 \le H, W \le 2048$; $1 \le \texttt{bins} \le 256$.
- Return a `(3, bins)` integer array: row $c$ is the histogram of channel $c$.

## Example

```python
image = np.array([[[0, 128, 255], [64, 128, 200]]], np.uint8)
solve(image, 4)
# [[1, 1, 0, 0],    channel 0: 0 → bin 0, 64 → bin 1
#  [0, 0, 2, 0],    channel 1: 128 → bin 2, twice
#  [0, 0, 0, 2]]    channel 2: 255 and 200 → bin 3
```

## Note

`bins` does not have to divide 256: with `bins = 3`, the bins hold 86, 85 and 85 values. Use the formula above rather than a fixed bin width.

With up to 256 bins, going over the image once per bin is too slow. One [scatter-add](concept:grouped-reductions) counts a whole channel.

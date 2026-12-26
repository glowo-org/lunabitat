---
title: Nearest-Neighbour Resize
subject: cv
rating: 900
tags: [geometry, resampling]
similar: [bilinear-resize]
skills: [image-resizing, interpolation, fancy-indexing]
after_ac: [fancy-indexing]
gist: Nearest-neighbour resize with half-pixel centres, exact in integer arithmetic, any dtype.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
samples: [0, 7]
---
The simplest way to resize: every output pixel copies the input pixel its **centre** falls into. Fast, blocky, and still what you want for label masks, where averaging two class ids makes no sense.

To see where a centre falls, draw input and output equally long and go straight across:

![The Example below. Each dot is the centre of an output pixel, and its line ends in the pixel it copies. In the column, the middle centre falls on a border and takes the pixel after it.](figure:centres)

With these half-pixel centres, output row $i$ of `out_h` rows comes from input row

```
src_i = ((2i + 1) * H) // (2 * out_h)
```

(integer division), and likewise for columns. This is $\lfloor (i + 0.5) \cdot H / \texttt{out\_h} \rfloor$ computed without floating-point error. Without the half, `i * H // out_h` uses the top edge of each output pixel instead of its centre: the column above would become 1, 1, 3.

## Task

```python
def solve(image: np.ndarray, out_h: int, out_w: int) -> np.ndarray
```

- `image` has shape `(H, W)`, any numeric dtype, $1 \le H, W \le 2048$; $1 \le \texttt{out\_h}, \texttt{out\_w} \le 4096$.
- Return an `(out_h, out_w)` array with the same dtype; values must match exactly.

## Example

```python
image = np.array([[1, 2], [3, 4]])
solve(image, 3, 4)
# [[1, 1, 2, 2],
#  [3, 3, 4, 4],
#  [3, 3, 4, 4]]
```

## Note

One array of row indices and one of column indices are enough: [fancy indexing](concept:fancy-indexing) does the rest without a loop.

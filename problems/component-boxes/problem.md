---
title: Bounding Boxes of Labels
subject: bits-and-bobs
rating: 1100
tags: [segmentation, vectorization, detection]
similar: [connected-components]
skills: [region-properties, grouped-reductions]
gist: Inclusive bounding box of every label of a label map, all in one pass.
composer: Opus 5.5
reviewer: Opus 5.6
after_ac: [grouped-reductions]
tolerance: 0
tables: [expected]
samples: [0, 7]
---
After [labelling connected components](concept:connected-components), you usually want each one's **bounding box**: to crop it, filter it by size, or report a detection. An image can hold thousands of them, so measure them all in **one pass** over the pixels.

Label 0 is background; the other labels are exactly $1, \dots, K$ (every one appears at least once). The box of label $k$ is $[x_0, y_0, x_1, y_1]$: the smallest column and row that contain it, then the largest column and row, both ends **inclusive**.

![The two boxes of the Example, with their corner pixels named. The box of label 2 also covers a background pixel.](figure:boxes)

## Task

```python
def solve(labels: np.ndarray) -> np.ndarray
```

- `labels` has shape `(H, W)`, non-negative integers, $1 \le H, W \le 2048$, $1 \le K \le 20\,000$.
- Return a `(K, 4)` integer array; row $k - 1$ is the box of label $k$.

## Example

```python
labels = np.array([[1, 1, 0],
                   [0, 2, 2],
                   [0, 0, 2]])
solve(labels)   # [[0, 0, 1, 0],
                #  [1, 1, 2, 2]]
```

## Note

Scanning the image once per label (`labels == k`) is $K$ full passes: with 20 000 labels, far too slow. One pass is enough, with a [scatter](concept:grouped-reductions) that keeps extremes instead of sums.

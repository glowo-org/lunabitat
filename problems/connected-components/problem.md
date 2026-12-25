---
title: Connected Components
subject: bits-and-bobs
rating: 1500
tags: [segmentation, graphs, bfs]
skills: [connected-components]
gist: Label the 4-connected components of a binary mask, numbered by first pixel in raster order.
composer: Opus 5.5
reviewer: Opus 5.6
label_maps: [expected]
samples: [0, 9]
after_ac: [breadth-first-search]
---
After thresholding, the next step is almost always "find the separate blobs". The mask only says which pixels are foreground, not which of them belong together. To count the blobs, or to measure each one, you first have to tell them apart.

Label every **4-connected component** of the foreground. Two foreground pixels are in the same component if you can walk from one to the other over foreground pixels, each step going up, down, left or right. A step across a corner does not count.

- Background pixels get label 0.
- Components get labels $1, 2, \dots, K$ in the order their **first pixel** appears in raster order (row by row from the top, left to right in each row).

![The labels of the Example below, with the first pixel of each component outlined. Components 2 and 4 touch only at the circled corner, so they are separate.](figure:labels)

## Task

```python
def solve(mask: np.ndarray) -> np.ndarray
```

- `mask` has shape `(H, W)`, dtype `bool`, $1 \le H, W \le 512$.
- Return an `(H, W)` integer array of labels.

## Example

```python
mask = np.array([[1, 1, 0, 1],
                 [0, 0, 0, 1],
                 [1, 0, 1, 0]], bool)
solve(mask)
# [[1, 1, 0, 2],
#  [0, 0, 0, 2],
#  [3, 0, 4, 0]]      (the diagonal neighbours 2 and 4 are not connected)
```

## Note

A [breadth-first search](concept:breadth-first-search) from one pixel of a component finds all the others. Keep its queue in a `collections.deque`, and the labels in a Python list of lists if numpy indexing per pixel feels slow.

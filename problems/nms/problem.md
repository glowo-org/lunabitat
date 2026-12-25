---
title: Non-Maximum Suppression
subject: cv
rating: 1200
tags: [detection, greedy]
similar: [box-iou]
skills: [non-maximum-suppression, intersection-over-union]
assumes: [intersection-over-union]
gist: Greedy non-maximum suppression of scored boxes, returning the kept indices in order.
composer: Opus 5.5
reviewer: Opus 5.6
tables: [boxes]
samples: [0, 5]
---
An object detector usually returns many overlapping boxes for the same object, and every extra one counts as a false detection. **NMS** aims to leave one box per object: keep the best, drop the boxes that overlap it too much, and go on with the rest.

The standard greedy algorithm:

1. Sort the boxes by `scores` in descending order. Boxes with equal scores keep their index order (smaller index first).
2. Take the first box that has not been removed and keep it.
3. Remove every remaining box whose [IoU](concept:intersection-over-union) with the kept box is **strictly greater** than `iou_threshold`.
4. Repeat from step 2 until no boxes are left.

A box that has been removed does not remove others.

![Two rounds with a threshold of 0.3, the boxes named by their scores. Each round keeps one box (green) and drops what overlaps it too much (dashed); blue boxes still wait. Box 0.7 is kept although its IoU with 0.8 is 0.33: 0.8 is already gone.](figure:two_rounds)

Boxes are $[x_1, y_1, x_2, y_2]$ with $x_1 \le x_2$ and $y_1 \le y_2$ (real coordinates of the top-left and bottom-right corners), so a box is $x_2 - x_1$ wide and $y_2 - y_1$ high. If the union has zero area, the IoU is 0.

## Task

```python
def solve(boxes: np.ndarray, scores: np.ndarray, iou_threshold: float) -> np.ndarray
```

- `boxes` has shape `(N, 4)`, `scores` has shape `(N,)`, $1 \le N \le 3000$, $0 \le \texttt{iou\_threshold} \le 1$.
- Return an integer array with the **indices** of the kept boxes, in the order they were kept (descending score).

## Example

```python
boxes = np.array([[0, 0, 10, 10], [1, 1, 11, 11], [20, 20, 30, 30]])
scores = np.array([0.9, 0.8, 0.7])
solve(boxes, scores, 0.5)  # [0, 2]  (IoU of boxes 0 and 1 is 81/119 > 0.5)
```

## Note

Mind "strictly greater": a box whose IoU equals the threshold is **not** removed.

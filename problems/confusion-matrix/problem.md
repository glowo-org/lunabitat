---
title: Confusion Matrix
subject: ml
rating: 800
tags: [metrics, classification, vectorization]
skills: [confusion-matrix, grouped-reductions]
after_ac: [grouped-reductions]
gist: Confusion matrix of integer class labels against predictions.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
tables: [expected]
samples: [0, 2]
---
Accuracy says how often a classifier is right, but not what it gets wrong. The **confusion matrix** shows which classes it mixes up, and how often. It is the starting point of precision, recall and per-class IoU.

$M[i, j]$ is the number of samples whose true class is $i$ and predicted class is $j$: rows are the true class, columns the predicted one. The diagonal holds the correct predictions; every other cell counts one kind of mistake.

![The Example below: each sample adds 1 to one cell. Sample $e$, of class 2 but predicted as 0, counts in row 2, column 0.](figure:pairs)

## Task

```python
def solve(y_true: np.ndarray, y_pred: np.ndarray, num_classes: int) -> np.ndarray
```

- `y_true`, `y_pred` have shape `(N,)`, integers in $[0, \texttt{num\_classes})$, $1 \le N \le 5\,000\,000$, $1 \le \texttt{num\_classes} \le 1000$.
- Return a `(num_classes, num_classes)` integer array.

## Example

```python
solve(np.array([0, 0, 1, 2, 2]), np.array([0, 1, 1, 2, 0]), 3)
# [[1, 1, 0],
#  [0, 1, 0],
#  [1, 0, 1]]
```

## Note

A Python loop over five million samples is too slow. One [scatter-add](concept:grouped-reductions) counts all the pairs; the same pair can come many times, and every time must count.

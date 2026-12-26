---
title: Per-Class Segmentation IoU
subject: cv
rating: 900
tags: [metrics, segmentation]
similar: [confusion-matrix, box-iou]
skills: [segmentation-metrics, confusion-matrix]
assumes: [confusion-matrix]
gist: Per-class IoU of a predicted label map against the ground truth.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-9
label_maps: [pred, gt]
samples: [0, 2]
---
Semantic segmentation gives every pixel a class. The share of correct pixels is a poor score: a model that misses every pedestrian can still have 99% of the pixels right. So models are scored by **IoU per class**: for class $c$, the pixels where both the prediction and the ground truth say $c$, divided by the pixels where either says $c$. Averaging over classes gives the famous mIoU, in which a small class counts as much as a large one.

$$
\mathrm{IoU}_c = \frac{\left|\, \texttt{pred} = c \text{ and } \texttt{gt} = c \,\right|}{\left|\, \texttt{pred} = c \text{ or } \texttt{gt} = c \,\right|}
$$

![Class 0 in the Example: one pixel is 0 in both maps, three are 0 in at least one. The other three pixels are correct too, but as class 1, so they do not count here.](figure:one_class)

A class that appears in neither map has nothing to get wrong: by convention, its IoU is 1.

## Task

```python
def solve(pred: np.ndarray, gt: np.ndarray, num_classes: int) -> np.ndarray
```

- `pred`, `gt` have the same shape `(H, W)`, integers in $[0, \texttt{num\_classes})$, $1 \le H, W \le 2048$, $1 \le \texttt{num\_classes} \le 256$.
- Return a `(num_classes,)` array of IoUs.

## Example

```python
pred = np.array([[0, 0, 1], [1, 1, 1]])
gt   = np.array([[0, 1, 1], [1, 1, 0]])
solve(pred, gt, 3)   # [1/3, 3/5, 1.0]
```

## Note

Going over the maps once per class gets slow with many classes. One [confusion matrix](concept:confusion-matrix) of the two maps is enough for every intersection and every union.

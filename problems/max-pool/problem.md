---
title: Max Pooling
subject: deep-learning
rating: 1000
tags: [cnn, pooling, vectorization]
similar: [median-filter]
skills: [pooling-and-strides, sliding-window-views]
after_ac: [sliding-window-views]
gist: 2D max pooling with window k and stride s over valid windows only.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 0
samples: [0, 8]
---
**Max pooling** shrinks a feature map by keeping only the strongest response in each window. It is how classic CNNs cut computation and gain a little **translation invariance**: the smaller map cares less about the exact place of a response.

![Each $2 \times 2$ window, one colour, keeps its largest value. On the right the pattern has moved by one pixel, and the output is the same: both peaks are still in their windows.](figure:moved)

With window size $k$ and stride $s$ (both 2 in the figure), output pixel $(i, j)$ is the maximum of `x[i·s : i·s + k, j·s : j·s + k]`. Only windows that fit entirely inside the input are used, so the output has $\lfloor (H - k) / s \rfloor + 1$ rows and $\lfloor (W - k) / s \rfloor + 1$ columns.

## Task

```python
def solve(x: np.ndarray, k: int, s: int) -> np.ndarray
```

- `x` has shape `(H, W)`, real values, $1 \le H, W \le 2048$; $1 \le k \le \min(H, W, 5)$, $1 \le s \le 8$.
- Return the pooled array.

## Example

```python
x = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 1, 2, 3]], float)
solve(x, 2, 2)   # [[6, 8]]       (the last row does not fill a window)
solve(x, 2, 1)   # [[6, 7, 8],
                 #  [9, 7, 8]]
```

## Note

Taking the maximum of one window at a time is too slow: there can be millions of them. All the [sliding windows](concept:sliding-window-views) can be read at once.

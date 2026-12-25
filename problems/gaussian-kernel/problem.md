---
title: Gaussian Kernel
subject: cv
rating: 900
tags: [filtering, gaussian]
skills: [gaussian-blur]
after_ac: [separable-filters]
gist: Build a normalised 2D Gaussian kernel of odd size.
composer: Opus 5.5
reviewer: Opus 5.6
tolerance: 1e-9
samples: [0, 3]
---
Smoothing replaces each pixel by a weighted average of the pixels around it, so noise gets weaker. The usual weights are the **Gaussian kernel**: the middle pixel counts most, and the weight of a neighbour falls with its distance, the same in every direction. Build one.

For an odd `size` and $r = \lfloor \texttt{size} / 2 \rfloor$, the unnormalised kernel is

$$
g[i, j] = \exp\!\left(-\frac{(i - r)^2 + (j - r)^2}{2\sigma^2}\right) \qquad \text{for } i, j \in [0, \texttt{size})
$$

Return it **normalised** so that its entries sum to 1: then smoothing makes the image neither brighter nor darker.

![Two 5 by 5 kernels (rounded), lighter where the weight is larger, with the middle row of each as bars below. Both kernels sum to 1; the larger $\sigma$ spreads the weight wider.](figure:two_widths)

## Task

```python
def solve(size: int, sigma: float) -> np.ndarray
```

- `size` is odd, $1 \le \texttt{size} \le 101$; $0.1 \le \sigma \le 50$.
- Return a `(size, size)` array.

## Example

```python
solve(3, 1.0)
# [[0.0751, 0.1238, 0.0751],
#  [0.1238, 0.2042, 0.1238],
#  [0.0751, 0.1238, 0.0751]]   (rounded)
```

## Note

The textbook factor $1 / (2\pi\sigma^2)$ does not normalise this kernel: it is right for the whole continuous Gaussian, not for a few samples of it.

The Gaussian is a [separable filter](concept:separable-filters), which makes blurring with it cheap. Next: *Separable Gaussian Blur*.

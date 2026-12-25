---
title: Percentile Contrast Stretch
subject: cv
rating: 900
tags: [intensity, normalization]
similar: [histogram-equalization]
skills: [histograms-and-tone-curves]
gist: Percentile contrast stretch of a grey image to [0, 1], clipping the extremes.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-9
samples: [0, 6]
---
A [min–max stretch](concept:min-max-stretch) is ruined by a single **hot pixel**, a broken sensor spot that always reads too bright: everything else is squashed near 0. A **percentile stretch** ignores the extremes: map the $p$-th [percentile](concept:percentile) to 0, the $(100 - p)$-th to 1, and [clip](concept:clip) what falls outside.

![Red frame: the hot pixel. It leaves the min–max stretch almost black; the percentile stretch ($p = 2$) clips it, and the house is clear.](figure:hot_pixel)

$$
\mathrm{lo} = \operatorname{percentile}(\texttt{image}, p) \qquad \mathrm{hi} = \operatorname{percentile}(\texttt{image}, 100 - p)
$$

$$
\texttt{out} = \operatorname{clip}\!\left(\frac{\texttt{image} - \mathrm{lo}}{\mathrm{hi} - \mathrm{lo}},\ 0,\ 1\right)
$$

What matters is how many pixels are hot, not how bright they are. While fewer than about $p$ percent are, $\mathrm{hi}$ stays among the normal values, and the hot ones are clipped to 1.

Percentiles use numpy's default (linear interpolation), i.e. `np.percentile(image, p)`. If $\mathrm{hi} = \mathrm{lo}$, return all zeros.

## Task

```python
def solve(image: np.ndarray, p: float) -> np.ndarray
```

- `image` has shape `(H, W)`, real values, $1 \le H, W \le 2048$; $0 \le p < 50$.
- Return the `(H, W)` stretched image.

## Example

```python
image = np.arange(100, dtype=float)[None, :]   # 0, 1, …, 99 ...
image[0, -1] = 1000                            # ... with one hot pixel at the end
solve(image, 0)[0, 50]   # 0.05: lo = 0, hi = 1000, everything is squashed near 0
solve(image, 5)[0, 50]   # ≈ 0.506: lo = 4.95, hi = 94.05, the hot pixel is clipped to 1
```

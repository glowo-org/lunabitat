---
title: Percentile Contrast Stretch
tier: 1
rating: 900
tags: [intensity, normalization]
similar: [histogram-equalization]
skills: [intensity-stretch]
gist: Percentile contrast stretch of a grey image to [0, 1], clipping the extremes.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 1e-9
samples: [0, 6]
---
X-ray, thermal and night images often use only a narrow band of grey levels, so they look flat. A **contrast stretch** spreads that band over the whole range, from 0 (black) to 1 (white).

![A flat image and two stretches of it. Red: a **hot pixel**, a faulty sensor pixel that reads far too bright. Middle: the smallest value goes to 0 and the largest to 1. Right: the stretch you will write.](figure:three_images)

Each stretch chooses two grey levels: $\mathrm{lo}$ goes to 0, $\mathrm{hi}$ goes to 1, and the levels between them follow a straight line. Below $\mathrm{lo}$ the output stays 0 and above $\mathrm{hi}$ it stays 1: those values are **clipped**.

![Blue: the line. Grey: how many pixels have each level. Green: the outputs of all the pixels but the hot one.](figure:two_lines)

Left, the **min–max stretch**: $\mathrm{lo}$ and $\mathrm{hi}$ are the minimum and the maximum. One hot pixel pulls $\mathrm{hi}$ far to the right and leaves all the others dark. Right, the **percentile stretch** with $p = 5$: $\mathrm{lo}$ is the 5th percentile and $\mathrm{hi}$ the 95th. They lie a little inside the two ends of the sorted values, so in a large image one hot pixel hardly moves them.

**Percentiles.** Sort the values. The $p$-th percentile is the value $p$ percent of the way through the list: the 0th is the smallest, the 100th the largest.

![The sorted list 10, 20, 40, 50, 100, spread evenly from 0 to 100 percent. Purple: $\mathrm{lo}$ and $\mathrm{hi}$ for $p = 10$, the 10th and the 90th percentile.](figure:percentile_of_a_list)

The 10th percentile lies $10 / 25 = 0.4$ of the way from the first dot to the second, so its value is 0.4 of the way from 10 to 20: 14. This is **linear interpolation**, the default of `np.percentile(image, p)`. The stretch is then

$$
\mathrm{lo} = \operatorname{percentile}(\texttt{image}, p) \qquad \mathrm{hi} = \operatorname{percentile}(\texttt{image}, 100 - p)
$$

$$
\texttt{out} = \operatorname{clip}\!\left(\frac{\texttt{image} - \mathrm{lo}}{\mathrm{hi} - \mathrm{lo}},\ 0,\ 1\right)
$$

If $\mathrm{hi} = \mathrm{lo}$, return all zeros.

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

In the second call, the 100 sorted values have 99 steps between them, and 5 percent of 99 is 4.95. The values start $0, 1, 2, \dots$, so $\mathrm{lo} = 4.95$. Then 50 becomes $(50 - 4.95) / (94.05 - 4.95) \approx 0.506$.

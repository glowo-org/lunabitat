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
A photo taken in dull light uses only a few grey levels, all close together. A **stretch** spreads them out: the darkest level becomes 0, the brightest becomes 1, and the levels between them keep their order and their relative distances. It makes a dull photo easier to see. Programs also use it before they compare photos taken in different light.

The **min–max stretch** takes the smallest and the largest value of the image as the two ends. One bad pixel is enough to ruin it. A **hot pixel** is a broken spot of the sensor that always reads far too bright. Look at what it does, and at the stretch of this problem on the right:

![The same photo three times, with its hot pixel in a red frame. Min–max stretch: only the hot pixel is white, and everything else is nearly black. Percentile stretch (next section, here with $p = 2$): the hot pixel is simply white too, and the house is clear.](figure:hot_pixel)

The **percentile stretch** does not use the extremes as its ends. It picks $\mathrm{lo}$ so that about $p$ percent of the pixels are darker, and $\mathrm{hi}$ so that about $p$ percent are brighter.

The figures of the photo use the usual scale from 0 (black) to 255 (white). Your `image` can hold any real values.

![The histogram of the photo: the taller the bar, the more pixels have grey levels near it. Add one hot pixel and max jumps to 255, while $\mathrm{lo}$ and $\mathrm{hi}$ stay where they are. Here $p = 2$.](figure:ranges)

**The two ends.** They are percentiles of all the values in the image:

$$
\mathrm{lo} = \operatorname{percentile}(\texttt{image}, p) \qquad \mathrm{hi} = \operatorname{percentile}(\texttt{image}, 100 - p)
$$

To find a percentile, sort the $N = H \cdot W$ values and number their positions from $0$ to $N - 1$. The $p$-th percentile is the value at position $(N - 1)\,p / 100$. When this falls between two positions, read the value on the straight line between the two neighbours (linear interpolation). This is numpy's default, `np.percentile(image, p)`.

For example, take the five values 2, 4, 7, 8, 12 and $p = 10$. The position is $4 \cdot 0.1 = 0.4$, which is 0.4 of the way from 2 to 4. So $\mathrm{lo} = 2 + 0.4 \cdot 2 = 2.8$. For $\mathrm{hi}$, use $100 - p = 90$: position $4 \cdot 0.9 = 3.6$, so $\mathrm{hi} = 8 + 0.6 \cdot 4 = 10.4$.

![The five sorted values. Position 0.4 gives $\mathrm{lo} = 2.8$ (blue), and position 3.6 gives $\mathrm{hi} = 10.4$ (orange).](figure:between_positions)

**The stretch.** Send $\mathrm{lo}$ to 0 and $\mathrm{hi}$ to 1, with a straight line between them. What falls outside is **clipped**: below $\mathrm{lo}$ it becomes 0, above $\mathrm{hi}$ it becomes 1.

$$
\texttt{out} = \operatorname{clip}\!\left(\frac{\texttt{image} - \mathrm{lo}}{\mathrm{hi} - \mathrm{lo}},\ 0,\ 1\right)
$$

![Each stretch as a graph, over the histogram of the photo with its hot pixel. The percentile stretch (green) climbs where the pixels are, and is flat below $\mathrm{lo}$ and above $\mathrm{hi}$. The min–max stretch (dashed) climbs slowly from the smallest value all the way to the hot pixel.](figure:stretch_line)

**No range at all.** If $\mathrm{hi} = \mathrm{lo}$, there is nothing to stretch, and the formula would divide by zero. Return all zeros. This happens when every pixel has the same value. It can also happen when only a few pixels differ from the rest.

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

With $p = 0$ the two ends are the smallest and the largest value: this is the min–max stretch. With $p = 5$ the hot pixel no longer sets the scale.

## Note

The stretch ignores bad pixels only when they are few: less than about $p$ percent of the image at each end. But every good pixel beyond $\mathrm{lo}$ or $\mathrm{hi}$ is clipped too, and its detail is lost. So $p$ is usually small, 1 or 2.

---
title: Histogram Equalization
tier: 1
rating: 1300
tags: [intensity, histogram]
skills: [histogram-cdf, histogram, lookup-table]
gist: Histogram equalization of a uint8 image through its CDF, exact to the pixel.
composer: Opus 5.5
reviewer: Opus 5.5
tolerance: 0
tl_min: 0.3
tl_factor: 10
samples: [0, 8]
---
In a photo of a dark room with one lamp, almost all pixels crowd into a few dark grey levels, and the details are hard to see. In a washed-out photo they crowd into a few middle ones. **Histogram equalization** pulls the crowded levels apart.

![A tiny dark room with a lamp. Middle: all levels spread by the same factor, to fill 0 to 255. The lamp takes 255, so the room stays dark. Right: what you will write.](figure:three_images)

The middle image follows a straight line from grey level in to grey level out, as in *Percentile Contrast Stretch*. You will use a curve instead, made by counting pixels.

**Count.** The histogram $\mathrm{hist}[v]$ is the number of pixels with grey level $v$. The **cumulative distribution function (CDF)** counts the pixels of level $v$ or darker: $\mathrm{cdf}[v] = \mathrm{hist}[0] + \dots + \mathrm{hist}[v]$.

![Grey columns: the histogram of the room. Blue: its CDF, a staircase. Each step is as high as the column under it.](figure:staircase)

This staircase is our curve. Its heights only have to be rescaled, to run from 0 to 255.

**Rescale.** $N$ is the number of pixels, and $\mathrm{cdf}_\text{min}$ is the **smallest non-zero** value of $\mathrm{cdf}$: how many pixels have the darkest level of the image (the purple 3 in the figure above). Each pixel $v$ becomes

$$
\operatorname{round}\!\left(\frac{\mathrm{cdf}[v] - \mathrm{cdf}_\text{min}}{N - \mathrm{cdf}_\text{min}} \cdot 255\right)
$$

![Left: the same staircase, rescaled. Green: what comes out for each level of the room. Right: the columns of the histogram keep their heights and only move.](figure:curve_and_result)

Many pixels have level 60, so the curve climbs a lot there: levels 40 and 60 were 20 apart and are now 105 apart. Only 3 have level 180, so levels 100 and 180 come closer: from 80 apart to 45.

- **Why subtract $\mathrm{cdf}_\text{min}$?** It makes the darkest pixels 0. Without it, they would become $3/20 \cdot 255 \approx 38$, and nothing would be black.
- **Rounding.** $\operatorname{round}(x)$ is $\lfloor x + 0.5 \rfloor$: a half always goes up, so 42.5 gives 43. `np.round` sends a half to the nearest even number, here 42.
- **All pixels equal.** Then $N = \mathrm{cdf}_\text{min}$ and the formula divides by 0: return the image unchanged.

## Task

```python
def solve(image: np.ndarray) -> np.ndarray
```

- `image` has shape `(H, W)`, dtype `uint8`, $1 \le H, W \le 2048$.
- Return an `(H, W)` `uint8` array; every pixel must match exactly.

## Example

```python
image = np.array([[52, 55], [61, 52]], np.uint8)
solve(image)  # [[0, 128], [255, 0]]
```

Two pixels have the darkest level, 52, so $\mathrm{cdf}_\text{min} = 2$. Three pixels are 55 or darker, so 55 becomes $\frac{3 - 2}{4 - 2} \cdot 255 = 127.5$, rounded to 128 (by `np.round` too, since 128 is even).

## Note

The output depends only on the grey level. So compute 256 outputs once, in a **lookup table** (an array whose entry $v$ is the output for level $v$), and apply it to the whole image with `lut[image]` instead of processing pixel by pixel. The formula is negative for levels darker than the darkest pixel, but no pixel reads those entries.

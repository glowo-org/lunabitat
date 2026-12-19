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
Think of a photo taken at night. Its pixels use only a few dark grey levels, and all the brighter levels stay empty. The house and the tree are in the photo, but their greys are so close together that you can hardly see them. **Histogram equalization** spreads the levels out, so that the darkest becomes 0 and the brightest becomes 255. It is a common first step on X-ray images and on dark or foggy photos, before a person or a program looks at them.

![A dark picture and the same picture equalized. Under each one is its histogram: for every grey level from 0 to 255, a bar that counts the pixels with that level.](figure:night_scene)

How far should each level move? The idea is to give the most room to the levels that many pixels use. There are three steps: count the pixels, add up the counts, and read the new levels from the sums.

**Count.** Let $N$ be the number of pixels of the image. The **histogram** $\mathrm{hist}[v]$ is the number of pixels with value $v$, for each $v$ from 0 to 255.

**Add up.** Now go through the levels from dark to bright and keep a running total. This is the **cumulative distribution function**, or CDF, here as a count of pixels:

$$
\mathrm{cdf}[v] = \mathrm{hist}[0] + \mathrm{hist}[1] + \dots + \mathrm{hist}[v]
$$

So $\mathrm{cdf}[v]$ tells you how many pixels have the value $v$ or a darker one. Drawn over the levels, it is a staircase. Each level of the image is a step, and the step is as high as the bar of that level. The last step reaches $N$.

Here is a small image of 20 pixels that you can follow by hand.

![An image of $N = 20$ pixels, its histogram, and its CDF. The bars 5, 6, 4, … become the steps of the staircase: 5, then $5 + 6 = 11$, then $11 + 4 = 15$, and so on up to 20.](figure:count_and_add)

**Read the new levels.** Look at the same staircase with a second scale on its right, in green. Start at a level, go up to the top of its step, then go across to the green scale. There you read the new level.

![The staircase of the small image turns a level in (blue) into a level out (green): 40 becomes 102. The green 0 is at the height of the first step, not at the floor, and the green 255 is at the height of the last step.](figure:levels_in_and_out)

Look at the heights of the steps. The first step, at the darkest level, has height $\mathrm{cdf}_\text{min}$: the **smallest non-zero** value of $\mathrm{cdf}$. The last step, at the brightest level, has height $N$. We want the first to become 0 and the last to become 255. So subtract $\mathrm{cdf}_\text{min}$, divide by $N - \mathrm{cdf}_\text{min}$, and multiply by 255. Each pixel with value $v$ becomes

$$
\operatorname{round}\!\left(\frac{\mathrm{cdf}[v] - \mathrm{cdf}_\text{min}}{N - \mathrm{cdf}_\text{min}} \cdot 255\right), \qquad \operatorname{round}(x) = \lfloor x + 0.5 \rfloor
$$

With this $\operatorname{round}$, a number exactly halfway between two integers goes up.

In the small image, $\mathrm{cdf}_\text{min} = 5$ and $N = 20$. The level 40 has $\mathrm{cdf}[40] = 11$, so it becomes $\frac{11 - 5}{20 - 5} \cdot 255 = 102$, as in the figure.

Look at where the bars go. Level 40 has many pixels, so its step is high, and it lands far from the level before it. Level 80 has a single pixel, so it lands close to the level before it.

![The histogram of the small image before (blue) and after (green), both on the range 0 to 255. Each bar keeps its height and moves to its new level.](figure:bars_move)

**One single level.** If all pixels are equal, the staircase has only one step, so $\mathrm{cdf}_\text{min} = N$ and the formula would divide by 0. There is nothing to spread: return the image unchanged.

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

The level 52 appears twice, 55 and 61 once each, so the CDF goes 2, 3, 4 and $\mathrm{cdf}_\text{min} = 2$. The level 55 becomes $\frac{3 - 2}{4 - 2} \cdot 255 = 127.5$, which rounds up to 128.

## Note

Two pixels with the same value always get the same new value. So compute the new level once for each of the 256 values, store them in a lookup table, and apply the table to the whole image at once with `lut[image]`. A Python loop over the pixels is too slow.

Be careful with `np.round`: it sends a half to the nearest *even* integer, so 0.5 becomes 0. Here 0.5 must become 1.

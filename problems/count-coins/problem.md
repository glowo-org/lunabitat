---
title: Count the Coins
tier: 2
libraries: [opencv]
rating: 1300
tags: [pipeline, segmentation, thresholding, connected-components]
similar: [otsu-threshold, connected-components]
skills: [foreground-mask, connected-components, noise-rejection]
gist: Count bright coins on an unevenly lit table with noise and small crumbs.
composer: Opus 5.5
reviewer: Opus 5.5
samples: [0]
---
Pills on a tray, cells under a microscope: counting things in a photo is everyday work for computer vision. Here a camera looks down at a table, and you count the coins.

![Top: an image with 7 coins. Bottom: the brightness of its pixels along the red line.](figure:scene_and_line)

Coins are bright discs with a radius of 8 to 20 pixels. There is always some table between two coins, and every coin lies whole inside the image. Four things make counting them hard:

- **Uneven light.** The table is brighter on one side: in the chart, its level climbs from left to right.
- **Noise.** The sensor adds a small random error to every pixel, so no part of the chart is flat.
- **Crumbs.** These specks, a few pixels wide, are **not** coins, but they are just as bright.
- **Sometimes no coin.** Some images show only the table, with its noise and perhaps crumbs.

**From brightness to pieces.** Choose a brightness level, a **threshold**: pixels above it become 1, all others 0. The result is a **mask**. A **connected component** is one piece of the mask: a group of 1-pixels in which you can walk from any pixel to any other, stepping up, down, left or right, and never on a 0.

![Masks of the same image for three thresholds. Black is 0. Each component has one colour, and colours repeat.](figure:three_masks)

Too low, and the bright side of the table joins several coins into one piece. Too high, and most coins break into bits. In between, each coin is one piece, but there are 12 pieces for 7 coins: five crumbs count too (the sixth lies on a coin).

There is no formula to implement here: the choices are yours.

## Task

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` has shape `(B, H, W)`, values in $[0, 1]$, $1 \le B \le 40$, $128 \le H, W \le 512$.
- Return a `(B,)` integer array: the number of coins in each image (0 to 15).

## Judging

A test passes if the count is exact on at least 95% of its images. With fewer than 20 images, that means all of them.

## Note

A typical pipeline: threshold, label the connected components, then reject those too small to be a coin. One threshold for the whole image works here, but think about why stronger uneven light could break it. *Otsu's Threshold* always finds two groups of pixels: what does it do when an image has no coin, or only one? *Connected Components* gives you the pieces.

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
A camera looks down at a table with some coins on it. Your program says how many coins there are. Counting cells under a microscope or pills on a tray is the same job: find the objects you want to count, and ignore everything else.

![One image. It holds five coins; the tiny specks are crumbs and do not count. The purple dashes mark the row of pixels that the next figure follows.](figure:table)

Here is what an image can hold:

- **Coins** are bright, round discs with a radius of 8 to 20 pixels, on a darker table. They never overlap or touch.
- **Crumbs** are tiny bright specks, a few pixels wide. They are **not** coins. An image has a few of them, or none.
- **Uneven light** makes the table brighter on one side. The side changes from image to image.
- **Sensor noise** moves the value of every pixel a little, up or down.

Now walk along the dashed row, from left to right, and plot the brightness of each pixel:

![Above, a strip of the image around the dashed row. Below, the brightness along that row. Compare the three peaks: the crumb's is about as high as the coins', but much narrower.](figure:brightness_along_row)

Look at the gray parts first. They are the table: the line shakes because of the noise, and it climbs slowly to the right because of the light. Then look at the three peaks. Brightness separates the coins from the table, but it does not separate a coin from a crumb.

## Task

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` has shape `(B, H, W)`, values in $[0, 1]$, $1 \le B \le 40$, $128 \le H, W \le 512$.
- Return a `(B,)` integer array: the number of coins in each image (0 to 15).

## Judging

A test passes if the count is exact on at least 95% of its images.

## Note

You choose the method. A typical pipeline has three steps:

1. **Threshold** the image: keep the pixels brighter than some value. This gives a mask, true on the bright pixels. One global threshold for the whole image works here, but think about why uneven lighting could break it.
2. **Label the connected components** of the mask: each group of bright pixels that touch becomes one piece.
3. **Reject** the pieces too small to be a coin, and count the rest.

![The mask of the first image, and its connected pieces, numbered. There are nine pieces but only five coins, so counting the pieces is not enough.](figure:mask_and_pieces)

The tier-1 problems *Otsu's Threshold* and *Connected Components* are the building blocks.

---
title: Count the Coins
subject: bits-and-bobs
libraries: [opencv]
rating: 1300
tags: [pipeline, segmentation, thresholding, connected-components]
similar: [otsu-threshold, connected-components]
skills: [classical-segmentation-pipelines, connected-components]
gist: Count bright coins on an unevenly lit table with noise and small crumbs.
composer: Opus 5.5
reviewer: Opus 5.5
samples: [0]
assumes: [connected-components]
---
A camera looks down at a table with some coins on it. Count them. Brightness separates the coins from the table, but a crumb is as bright as a coin: only size tells the two apart. Counting cells under a microscope or pills on a tray is the same job.

![One image, and the brightness along its dashed row. The crumb's peak is about as high as the coins', but much narrower.](figure:one_row)

Each image shows bright, round coins on a darker table: discs with a radius of 8 to 20 pixels that never overlap or touch. The lighting is uneven (the table is brighter on one side), there is sensor noise, and there may be a few crumbs: tiny bright specks a few pixels wide that are **not** coins.

## Task

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` has shape `(B, H, W)`, values in $[0, 1]$, $1 \le B \le 40$, $128 \le H, W \le 512$.
- Return a `(B,)` integer array: the number of coins in each image (0 to 15).

## Judging

A test passes if the count is exact on at least 95% of its images.

## Note

A typical pipeline: threshold (a global one works here, but think about why uneven lighting could break it), label [connected components](concept:connected-components), then reject components too small to be a coin.

The problems `otsu-threshold` and `connected-components` are the building blocks. [Otsu's method](concept:otsu-threshold) is one way to choose a threshold; think about what it does when an image has few coins, or none.

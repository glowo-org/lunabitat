---
title: Find the Laser Dot
subject: bits-and-bobs
rating: 1000
libraries: [opencv]
tags: [pipeline, color, segmentation, moments]
similar: [blob-moments, rgb-to-hsv]
skills: [color-thresholding]
after_ac: [color-thresholding]
gist: Locate a small saturated red laser dot among white highlights and dull red patches, within 2 pixels.
composer: Opus 5.5
reviewer: Opus 5.6
tables: [expected]
samples: [0]
---
A laser pointer is aimed at a cluttered wall. Find the dot. Other things on the wall are bright too, or red too. Only the dot is both at once, so ask for both.

Each RGB image shows a colourful, smoothly varying background, a few distractors (white highlights, and dull dark-red patches much larger than the dot), sensor noise, and exactly one **laser dot**: a small, bright, saturated red disc (radius 3 to 6 pixels). Return the dot's centre.

![An example scene, and in white what each rule catches. "Bright" alone also takes the highlight, "red" alone also takes the dull patch.](figure:one_rule_each)

## Task

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` has shape `(B, H, W, 3)`, RGB, values in $[0, 1]$, $1 \le B \le 30$, $120 \le H, W \le 480$.
- Return a `(B, 2)` array of centres $(x, y)$, $x$ = column, $y$ = row.

## Judging

An image counts as correct if your centre is within 2 pixels of the true one. A test passes if at least 95% of its images are correct.

## Note

- Cutting something out by a rule on the channels of each pixel is called [colour segmentation](concept:color-thresholding). The centre of what is left is its [centroid](concept:image-moments). One stray pixel far from the dot is enough to pull it more than 2 pixels away.
- "Bright" here is a high red channel, not a bright gray: in grayscale, the dot is about as dark as the wall.

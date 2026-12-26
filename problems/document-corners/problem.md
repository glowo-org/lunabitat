---
title: Find the Document Corners
subject: bits-and-bobs
libraries: [opencv]
rating: 1500
tags: [pipeline, segmentation, geometry]
similar: [homography-dlt, count-coins]
skills: [quadrilateral-corners, classical-segmentation-pipelines]
assumes: [classical-segmentation-pipelines]
gist: Find the four ordered corners of a sheet of paper on a textured desk, within 3 pixels.
composer: Opus 5.5
reviewer: Opus 5.6
tables: [expected]
samples: [0]
---
A phone scanner app needs the four corners of the sheet of paper before it can flatten it with a homography (see *Homography from Point Matches*). Find them: go from the photo to a [clean mask](concept:classical-segmentation-pipelines) of the sheet, and from the mask to four points in a fixed order. A corner is a single point: a few wrong pixels in the mask can move it, and cleaning can round it off.

Each image shows one bright sheet of paper on a darker, textured desk, seen roughly from above: the sheet is rotated by at most 20° and slightly distorted by perspective. Return its corners as $(x, y)$ pixel coordinates ($x$ = column, $y$ = row), in this order:

1. **TL** (top left): the corner with the smallest $x + y$
2. **TR** (top right): the corner with the largest $x - y$
3. **BR** (bottom right): the corner with the largest $x + y$
4. **BL** (bottom left): the corner with the smallest $x - y$

![A sheet turned by about 12°. All points of a blue line have the same $x + y$, all points of an orange line the same $x - y$.](figure:four_corners)

## Task

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` has shape `(B, H, W)`, values in $[0, 1]$, $1 \le B \le 20$, $200 \le H, W \le 600$.
- Return a `(B, 4, 2)` array of corners.

## Judging

An image counts as correct if all four corners are within 3 pixels of the true ones. A test passes if at least 95% of its images are correct.

## Note

The order above puts names on four corners you already have. Can $x + y$ and $x - y$ also help you find them in the mask?

The sheets here turn by at most 20°. What happens to the four names when a sheet is turned by 45°, and beyond?

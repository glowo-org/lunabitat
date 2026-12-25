---
title: Circle, Square or Triangle
subject: cv
libraries: [opencv]
rating: 1400
tags: [pipeline, shape, moments, classification]
similar: [blob-moments]
skills: [shape-invariants, image-moments]
gist: Classify filled shapes as circle, square or triangle from invariant shape features (95% accuracy).
composer: Opus 5.5
reviewer: Opus 5.6
samples: [0]
---
Each image contains one filled shape: a **circle** (class 0), a **square** (class 1) or an **equilateral triangle** (class 2), at a random position, size and rotation. Tell them apart.

No machine learning needed. Measure something that position, size and rotation do not change, an **invariant feature**: one good feature of this kind can replace a trained model. A ratio of two areas is one: think about how much of the smallest enclosing circle (around the centroid) each shape fills.

![Each class at two sizes and turns, in the smallest circle around its centroid (the dot) that holds it. The share of the circle that is blue depends only on the class.](figure:same_share)

## Task

```python
def solve(masks: np.ndarray) -> np.ndarray
```

- `masks` has shape `(B, H, W)`, dtype `bool`, one shape per image, $1 \le B \le 200$, $64 \le H, W \le 256$. Shapes are at least 20 pixels across.
- Return a `(B,)` integer array of class ids.

## Judging

A test passes with at least 95% accuracy.

## Note

The shapes are made of pixels, so even an invariant feature varies a little from image to image. Leave room for that when you separate the classes.

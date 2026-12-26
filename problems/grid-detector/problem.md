---
title: Boxes Around Glyphs
subject: cv
rating: 1800
tags: [detection, cnn, learning]
similar: [average-precision, nms, keypoint-heatmaps]
skills: [dense-object-detection, non-maximum-suppression]
assumes: [non-maximum-suppression]
gist: Find glyphs among clutter with boxes and classes, first one glyph per picture by regressing its box with a CNN (60% right at IoU 0.5), then none to six per picture, decoding a grid detector's raw output with NMS in numpy and training a one-stage grid detector in PyTorch within a GPU time budget (mean of mAP at IoU 0.5 and 0.75 at least 0.85).
composer: Fable 5.2
reviewer: Opus 5.6
---
A classifier says *what* is in a picture. A **detector** also says *where*: it draws a box around each object it finds and names it. A camera needs such a box to focus on a face, and a car needs one to brake for a pedestrian. But a picture may hold one object, or many, or none, and the output of a network always has the same size.

The goal of this problem is to know how such a network can still answer for any number of objects: every place in the picture is asked the same small question, *is there an object here?*, and answers only for itself.

The pictures are 96×96 and grey. They show **glyphs**, bright strokes on a darker background, of five kinds: class `0` is a plus, `1` a cross, `2` a ring, `3` a square and `4` a triangle.

A glyph is between 10 and 42 pixels wide and as much high. It is turned by up to 12° either way, its width and height are stretched separately, by up to a quarter each, and its stroke width and brightness vary. Around it there is clutter: 4 to 9 stray strokes, each 3 to 9 pixels long, sometimes across a glyph. The light is uneven, and there is sensor noise.

You train networks in PyTorch inside `solve`, on the GPU and within a time budget, and they are judged on pictures they have not seen. Each checkpoint names its measure and its bar.

## Boxes

The **box** of a glyph is the smallest upright rectangle around its ink, written `[x1, y1, x2, y2]`: its left, top, right and bottom side.

- `x` runs along the columns and `y` along the rows, in pixels, and both are real numbers: `[17.3, 40.9, 38.0, 66.2]` is a box.
- The top-left corner of the picture is `(0, 0)` and its bottom-right corner is `(96, 96)`. Pixel `image[r, c]` is the square from `(c, r)` to `(c + 1, r + 1)`.
- Every box lies at least one pixel inside the picture.

Two boxes are compared by their [IoU](concept:intersection-over-union): the area they share, divided by the area they cover together.

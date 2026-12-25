---
title: A blob's direction
kind: answer
fields: [dir, ratio]
label_dir: "The long axis of your blob: any vector along the direction in which its pixels have the largest variance, its $x$ in the top box and its $y$ (down) in the bottom box"
up_to_dir: scale
label_ratio: "The largest variance of the pixels of your blob along a direction, divided by the smallest"
---
A camera looks down at a part on a conveyor belt, and a robot must pick the part up. A threshold has marked the pixels that belong to the part. Together they are a **blob**. To grip the part, the robot must know which way it lies.

The pixels of the blob are a cloud of points too. The pixel in column $x$ and row $y$ is the point $(x, y)$. Columns and rows are counted from 0, and the rows are counted downwards.

![Your blob: {{ bn }} pixels of an image. The numbers along the bottom are the columns $x$, and the numbers at the left are the rows $y$.](figure:blob)

Two things describe how the blob lies:

- its **long axis**: the direction along which its pixels have the largest variance;
- how long and thin it is: the largest variance along a direction, divided by the smallest. A round blob has the ratio 1.

## Task

1. Find the long axis of your blob.
2. Find the ratio of its largest variance to its smallest.

## What to submit

- The long axis: any vector along it, of any length and with either sign. Its $x$ goes in the top box and its $y$ in the bottom box, with $y$ counted downwards.
- The ratio: one number. Type a fraction as `7/3`.

<!-- hints -->
Fractions? Do your two answers need $C$ itself?

<!-- hint -->
Twice $C$: what changes, and what stays?
<!-- /hints -->

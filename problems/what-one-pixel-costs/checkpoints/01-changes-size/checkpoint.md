---
title: The object changes size
kind: answer
fields: [shrunk, grown, s1]
label_shrunk: "The slope of the IoU at $s = {{ s0 }}$"
label_grown: "The slope of the IoU at $s = {{ g }}$"
label_s1: "The size $s$ above 1 at which the slope of the IoU is $-{{ show.k }}$"
---
The car comes closer to the camera, and it gets larger in the picture. Or it drives away, and it gets smaller. Its centre stays in the centre of the box.

After some time, each side of the object is $s$ times as long as the same side of the box. At $s = 1$ the box fits.

![The box (blue) and the object (orange), at two sizes $s$.](figure:two_sizes)

So the IoU depends on one number, $s$. Its slope says how much a small change of the size changes the IoU.

## The slope of a power

You need one rule for this. For every number $n$, the slope of $s^n$ is

$$
n\,s^{n-1}
$$

For example, the slope of $s^3$ at $s = 2$ is $3 \cdot 2^2 = 12$. The number $n$ may also be negative: $\frac{1}{s}$ is the power $s^{-1}$.

## What to submit

- The slope of the IoU at $s = {{ s0 }}$, where the object is smaller than the box.
- The slope of the IoU at $s = {{ g }}$, where the object is larger.
- The size $s$ above 1 at which the slope of the IoU is $-{{ show.k }}$.

A slope has a sign: it is negative where the IoU falls while $s$ grows.

<!-- hints -->
The IoU from the areas: which power of $s$?

<!-- hint -->
When $s > 1$, which area goes at the top of the fraction?
<!-- /hints -->

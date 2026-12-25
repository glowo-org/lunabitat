---
title: The ellipse of the cloud
kind: answer
fields: [lams, axis, half]
label_lams: "The largest and the smallest variance that your cloud has along a direction, for $C = {{ C | tex }}$: the largest in the top box"
label_axis: "A direction along which the variance of your cloud is largest: any vector along it, its $x$ in the top box"
up_to_axis: scale
label_half: "The two half-axes of the ellipse of your cloud, in pixels: the long one in the top box"
---
Turn the direction $d$ around the mean, and the variance $d^\top C\, d$ goes up and down. In one direction it is largest, and in one it is smallest. These two directions, and the spread along each, are the shape of the cloud.

People draw that shape as an ellipse around the mean, the **ellipse of the cloud**. A **half-axis** of an ellipse runs from its centre to its farthest point (the long one) or to its nearest point (the short one).

The long half-axis lies along the direction of the largest variance, the short one along that of the smallest, and each is as long as the standard deviation there.

The **standard deviation** is the square root of the variance. It is in pixels, as the points are; a variance is in pixels squared.

## Your cloud

$$
\mu = {{ mean | tex }} \qquad C = {{ C | tex }}
$$

In checkpoint 2 you measured two directions. Along $d_1$ the variance is ${{ sh.var1 }}$, and along $d_2$ it is ${{ sh.var2 }}$. Neither is the largest or the smallest that your cloud has.

![Your keypoints with the two directions of checkpoint 2. Each bar reaches one standard deviation from the mean $\mu$ (green), to both sides.](figure:two_bars)

## Task

1. Find the largest and the smallest variance of your cloud, over all directions $d$.
2. Find a direction along which the variance is largest.
3. Find the two half-axes of the ellipse of your cloud.

## What to submit

- The two variances: the largest in the top box, the smallest in the bottom box.
- The direction: any vector along it, of any length and with either sign. Its $x$ goes in the top box and its $y$ in the bottom box.
- The half-axes: the long one in the top box, the short one in the bottom box. Type a root as `sqrt(23)`.

<!-- hints -->
Which directions does $C$ only stretch?
<!-- /hints -->

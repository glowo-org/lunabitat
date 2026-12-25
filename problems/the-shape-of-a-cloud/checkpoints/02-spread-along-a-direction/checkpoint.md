---
title: Spread along a direction
kind: answer
fields: [var1, var2]
label_var1: "The variance of your cloud along $d_1 = {{ sh.d1 }}$"
label_var2: "The variance of your cloud along $d_2 = {{ sh.d2 }}$"
---
The diagonal of $C$ says how wide the cloud is along $x$ and along $y$. But a cloud can lie any way, so you need its spread along any direction.

A **direction** is a vector $d$ of length 1. Row $i$ of the centred table $X$ is a point as seen from the mean; call it $r_i$. Its **score** along $d$ is the dot product

$$
z_i = d \cdot r_i
$$

The score says how far the point is from the mean, counted along $d$ only. It is negative for a point on the other side of the mean. The **variance of the cloud along $d$** is the variance of its $N$ scores (divide by $N = {{ n }}$).

## Your cloud

From checkpoint 1 you have the mean, the centred table and the covariance matrix:

$$
\mu = {{ mean | tex }} \qquad X = {{ X | tex }} \qquad C = {{ C | tex }}
$$

Here are two directions:

$$
d_1 = {{ sh.d1 }} \qquad d_2 = {{ sh.d2 }}
$$

![Your keypoints and their mean $\mu$ (green). The two lines pass through the mean, one along $d_1$ (blue) and one along $d_2$ (orange).](figure:two_directions)

## Task

Find the variance of your cloud along $d_1$, and along $d_2$.

## What to submit

One number for each direction. Type a fraction as `23/4`.

<!-- hints -->
Square one score, with $r_i = (u, v)$. What appears?

<!-- hint -->
Their means over all points: seen these numbers already?
<!-- /hints -->

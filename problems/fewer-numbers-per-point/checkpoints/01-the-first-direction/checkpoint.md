---
title: The first direction
kind: answer
fields: [pc1, var1, share]
label_pc1: "The first principal direction $q_1$ of your {{ cloud.n }} pixels: a unit vector, its $a$ in the top box and its $b$ in the bottom box. Type a root as `3/sqrt(34)`"
up_to_pc1: sign
label_var1: "The variance of your cloud along $q_1$"
label_share: "The share of the total variance that $q_1$ holds: a fraction such as `5/8`"
---
Start in the plane, with two numbers per pixel. Take the brightness of a pixel away, and what is left is its **chroma**: a point $(a, b)$. The number $a$ grows from green towards red, and $b$ grows from blue towards yellow. A grey pixel has the chroma $(0, 0)$. These are the $a$ and $b$ of the Lab colour space.

A camera looks at an object of one colour. Light, shadow and the surface itself change that colour a little from pixel to pixel. Here is the chroma of {{ cloud.n }} of its pixels, one pixel per row:

$$
P = {{ cloud.P | tex }}
$$

![Your {{ cloud.n }} pixels in the chroma plane, each drawn in its own colour, all at the same brightness.](figure:chroma_cloud)

The cloud is longer one way than the other. Two things describe that.

**The first principal direction** of a cloud is the unit vector $q_1$ along which the variance of the cloud is largest. The vector $-q_1$ lies along the same line and works just as well.

**Its share.** The cloud has a variance along $a$ and a variance along $b$. Their sum is the **total variance** of the cloud. The share of $q_1$ is the variance along $q_1$, divided by the total variance. With a share near 1, the pixels differ almost only along $q_1$, and one number per pixel is nearly enough.

## Task

1. Find the first principal direction $q_1$ of your cloud.
2. Find the variance of your cloud along $q_1$.
3. Find the share of the total variance that $q_1$ holds.

## What to submit

- $q_1$: a unit vector, its $a$ in the top box and its $b$ in the bottom box. Either sign passes. Type an entry with a square root as it is, for example `3/sqrt(34)`.
- The variance along $q_1$: one number.
- The share: a fraction such as `5/8`.

For your cloud the mean, the covariance matrix and its eigenvalues are whole numbers.

---
title: "Principal components: one number for a pixel"
kind: answer
skills: [principal-component-analysis]
fields: [pc1, share, back]
up_to_pc1: sign
label_pc1: "The first principal direction $q_1$ of the cluster with $C = {{ sh.C }}$: a unit vector, its $a$ in the top box and its $b$ in the bottom box. Either sign passes"
label_share: "The share of the total variance of the cluster that $q_1$ holds"
label_back: "The pixel $p = ({{ pix | join(', ') }})$, rebuilt from its score along $q_1$: its $a$ in the top box, its $b$ in the bottom box"
---
From checkpoint 1 you have the mean and the covariance matrix of your cluster:

$$
\mu = {{ sh.mean }} \qquad C = {{ sh.C }}
$$

The tracker wants to keep one number for each pixel of the object.

- The **first principal direction** $q_1$ of the cluster is the unit vector along which the variance of the samples is largest.
- The **share** of $q_1$ is that variance, divided by the **total variance**: the variance of $a$ plus the variance of $b$.
- The **score** of a pixel along $q_1$ says how far the pixel lies from the mean $\mu$, counted along $q_1$ only: positive on the side to which $q_1$ points, negative on the other.
- A pixel **rebuilt** from its score along $q_1$ is the point of the line through $\mu$ along $q_1$ that has this score.

In a later frame, a pixel of the object has the chroma

$$
p = {{ pix | tex }}
$$

![Your samples with their mean $\mu$, and the pixel $p$ of the later frame (the square).](figure:new_pixel)

## What to submit

- $q_1$: its $a$ in the top box and its $b$ in the bottom box. Either sign passes. Type a root as it is, for example `3/sqrt(34)`.
- The share of $q_1$: one number.
- The pixel $p$, rebuilt from its score along $q_1$: its $a$ in the top box and its $b$ in the bottom box.

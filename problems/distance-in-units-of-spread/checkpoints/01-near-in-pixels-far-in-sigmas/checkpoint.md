---
title: Near in pixels, far in sigmas
kind: answer
fields: [e2, m2]
label_e2: "The squared plain distances from $\mu = ({{ mu | join(', ') }})$: $\lVert a - \mu \rVert^2$ for $a = ({{ a | join(', ') }})$ in the top box, $\lVert b - \mu \rVert^2$ for $b = ({{ b | join(', ') }})$ in the bottom box"
label_m2: "The squared Mahalanobis distances from the cloud with $C = {{ C | tex }}$: $d_M(a)^2$ in the top box, $d_M(b)^2$ in the bottom box"
---
Here is one track. The tracker predicts the person at $\mu$, and the cloud of places where the person may be has the covariance matrix $C$. The detector found two people, at $a$ and at $b$. Each position that it finds is a **detection**.

$$
\mu = {{ mu | tex }} \qquad C = {{ C | tex }} \qquad a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

![Your track: the predicted position $\mu$ with the ellipse of its cloud (green), and the two detections.](figure:track)

**In pixels.** The plain distance from $\mu$ to a position $p$ is the length $\lVert p - \mu \rVert$.

**In units of the cloud.** *The Shape of a Cloud* found the ellipse of a cloud: a position $p$ lies on it when

$$
(p - \mu)^\top C^{-1} (p - \mu) = 1
$$

Let this ellipse grow around $\mu$ until it passes through $p$. It keeps its shape: both half-axes grow by the same factor. This factor is the **Mahalanobis distance** $d_M(p)$ from the cloud to $p$. It is 1 on the ellipse itself, and 2 on the ellipse with half-axes twice as long. Inside the ellipse it is less than 1.

Along its two axes, the ellipse reaches one standard deviation of the cloud. So people count this distance in standard deviations, or **sigmas**, after the letter $\sigma$: "$p$ is 2 sigmas away" means $d_M(p) = 2$.

For example, take $\mu = (0, 0)$ and $C = \begin{bmatrix} 16 & 0 \\ 0 & 1 \end{bmatrix}$. The ellipse reaches 4 along $x$ and 1 along $y$. Its half-axes must become twice as long to reach $(8, 0)$, so that position is 2 sigmas away. The position $(0, 3)$ is much nearer in pixels, and it is 3 sigmas away.

## Task

For each of your two detections, find the square of its plain distance from $\mu$, and the square of its Mahalanobis distance from the cloud.

## What to submit

- The squared plain distances: that of $a$ in the top box, that of $b$ in the bottom box. Both are whole numbers.
- The squared Mahalanobis distances, in the same order. Type a fraction as `47/12`. You need not reduce it.

The squares are asked so that no answer has a root.

<!-- hints -->
At the example's $(8, 0)$, what is the equation's left side?

<!-- hint -->
Take $p$ on the ellipse and double $p - \mu$. Left side?
<!-- /hints -->

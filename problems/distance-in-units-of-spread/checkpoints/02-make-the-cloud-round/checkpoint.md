---
title: Make the cloud round
kind: answer
fields: [W, za, zb]
label_W: "The whitening matrix $W = C^{-1/2}$ of the cloud with $C = {{ C | tex }}$: the symmetric one, which turns nothing"
label_za: "Your detection $a = ({{ a | join(', ') }})$, whitened: $z_a = W(a - \mu)$ with $\mu = ({{ mu | join(', ') }})$"
label_zb: "Your detection $b = ({{ b | join(', ') }})$, whitened: $z_b = W(b - \mu)$"
---
In the image your cloud is long one way and narrow the other, and a plain ruler is unfair there. So change the picture and keep the plain ruler: move every position so that the cloud becomes round, with the standard deviation 1 in every direction. This is called **whitening** the cloud.

![Sixty of the places where the person may be, with the ellipse of your cloud (green) and your two detections.](figure:cloud)

A matrix does it, the **whitening matrix** $W$. A position $p$ of the image moves to

$$
z = W(p - \mu)
$$

Your $W$ turns nothing: a step along an axis of the cloud keeps its direction, and only its length changes. There is one such matrix. It is symmetric, and it is written

$$
W = C^{-1/2}
$$

For the cloud of the example in checkpoint 1, $C = \begin{bmatrix} 16 & 0 \\ 0 & 1 \end{bmatrix}$, the axes of the cloud are the axes of the image, and $W = \begin{bmatrix} 1/4 & 0 \\ 0 & 1 \end{bmatrix}$. It makes every step along $x$ four times shorter and leaves $y$ as it is. Your cloud lies at a slant, so your $W$ has no zero.

## Your track

$$
\mu = {{ mu | tex }} \qquad C = {{ C | tex }} \qquad a = {{ a | tex }} \qquad b = {{ b | tex }}
$$

## Task

1. Find $W$ for your cloud.
2. Whiten your two detections: $z_a = W(a - \mu)$ and $z_b = W(b - \mu)$.

Before you submit, compute the squared lengths of $z_a$ and $z_b$. Have you seen these two numbers before?

## What to submit

- $W$: two rows of two boxes. Its entries are fractions; type one as `5/3`.
- $z_a$ and $z_b$: the first entry in the top box, the second in the bottom box.

<!-- hints -->
How many pixels is one sigma along each axis of the cloud?

<!-- hint -->
Which two layers make $W$, as in *Two Stretches at Right Angles*?
<!-- /hints -->

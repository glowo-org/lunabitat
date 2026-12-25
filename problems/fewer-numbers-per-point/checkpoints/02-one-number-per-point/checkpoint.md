---
title: One number per point
kind: answer
fields: [scores, back, mse]
label_scores: "The scores of your {{ cloud.n }} pixels along $q_1 = {{ two.q1 }}$, in the order of the rows of $P$, row 1 in the top box.{% if not two.rational %} Type a root as `-7/sqrt(34)`{% else %} Type a fraction as `23/4`{% endif %}"
up_to_scores: sign
label_back: "Pixel {{ cloud.k }}, the row $({{ two.pk | join(', ') }})$ of $P$, rebuilt from its score: its $a$ in the top box and its $b$ in the bottom box"
label_mse: "The mean squared error of your {{ cloud.n }} rebuilt pixels"
---
Now keep one number for each pixel, its place along $q_1$, and throw the pixel itself away. How much of the pixel can you get back?

**The score.** Row $i$ of the centred table $X$ is pixel $i$ as seen from the mean; call it $r_i$. Its **score** along $q_1$ is the dot product $z_i = q_1 \cdot r_i$, as in *The Shape of a Cloud*. This is the one number that is kept.

**The rebuilt pixel.** To rebuild a pixel from its score, start at the mean and go $z_i$ times the vector $q_1$:

$$
\hat p_i = \mu + z_i\, q_1
$$

That is a point of the line through the mean along $q_1$. It is the pixel itself only when the pixel lies on that line.

**The error.** The error of a rebuilt pixel is its distance from the true pixel. The **mean squared error** is the mean of the $N$ squared errors. It says how much is lost when one number stands for a pixel.

## Your cloud

From checkpoint 1 you have

$$
\mu = {{ cloud.mean | tex }} \qquad X = {{ cloud.X | tex }} \qquad C = {{ cloud.C | tex }} \qquad q_1 = {{ two.q1 }}
$$

and the variance of your cloud along $q_1$ is $\lambda_1 = {{ cloud.lam1 }}$.

![Your pixels with the numbers of their rows, their mean $\mu$, and the line through the mean along $q_1$.](figure:principal_line)

## Task

1. Find the scores of all {{ cloud.n }} pixels along $q_1$.
2. Rebuild pixel {{ cloud.k }}, the row $({{ two.pk | join(', ') }})$ of $P$, from its score.
3. Find the mean squared error of your {{ cloud.n }} rebuilt pixels.

## What to submit

- The scores: {{ cloud.n }} numbers, in the order of the rows of $P$. They take the sign of $q_1$: with $-q_1$ every score changes its sign, and that list passes too. A list with only some of its signs changed does not pass.{% if not two.rational %} Type an entry with a square root as it is, for example `-7/sqrt(34)`.{% endif %}
- The rebuilt pixel: its $a$ in the top box and its $b$ in the bottom box. Type a fraction as `23/4`.
- The mean squared error: one number.

<!-- hints -->
For the error: $\mu$, a pixel, its rebuilt pixel. What triangle?

<!-- hint -->
The mean of all $\lVert r_i \rVert^2$: can $C$ tell you?
<!-- /hints -->

---
title: "Condition number: how far noise moves a flow"
kind: answer
skills: [condition-number]
fields: [kB, k4, worst]
label_kB: "The condition number $\kappa(B)$ of $B = {{ B | tex }}$. Type a root as `sqrt(19)`"
label_k4: "The condition number $\kappa(B_4)$ of the window of four pixels, $B_4 = {{ k5.B4 | tex }}$"
label_worst: "The largest length that the change $\delta f$ of the least-squares flow can have when noise changes the readings by a vector of length 1: for $B$ in the top box, for $B_4$ in the bottom box. You can type roots and fractions"
---
The tracker lets the second window grow by one pixel, whose gradient is $({{ g | join(', ') }})$:

$$
B = {{ B | tex }} \qquad B_4 = {{ k5.B4 | tex }}
$$

![The window of four pixels. Pixel 4, in the thick frame, is the new one.](figure:four_pixels)

The **condition number** of a matrix with independent columns is its largest singular value divided by its smallest:

$$
\kappa = \frac{\sigma_{\max}}{\sigma_{\min}}
$$

In a frame, noise changes the readings of a window by a vector $\delta b$ of length 1, in a direction that nobody knows. The least-squares flow of the window then changes by $\delta f$.

## What to submit

- $\kappa(B)$, for the three pixels.
- $\kappa(B_4)$, for the four pixels.
- The largest length that $\delta f$ can have: for $B$ in the top box, for $B_4$ in the bottom box.

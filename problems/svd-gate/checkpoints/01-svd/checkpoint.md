---
title: "Singular values: the flow a window reads strongest"
kind: answer
skills: [svd]
fields: [sigmas, v1, a1]
up_to_v1: sign
up_to_a1: sign
label_sigmas: "The singular values of $A = {{ A | tex }}$: $\sigma_1$, the largest $\lVert A\,d \rVert$ over all unit flows $d$, in the top box, and $\sigma_2$, the smallest, in the bottom box. Type a root as `sqrt(19)`"
label_v1: "$v_1$: a unit flow $d$ with $\lVert A\,d \rVert = \sigma_1$, its $u$ entry in the top box. Type a root as `3/sqrt(19)`"
label_a1: "$A\,v_1$: the readings of the three pixels for that flow, pixel 1 in the top box"
---
Your first window, with the gradient of pixel $i$ in row $i$:

$$
A = {{ A | tex }}
$$

![Your window. The arrow on a pixel is its gradient, and the two numbers under it are $(I_x, I_y)$.](figure:window_a)

For a unit flow $d$ the three pixels read $A\,d$. The **singular values** $\sigma_1 \ge \sigma_2$ of $A$ are the largest and the smallest length $\lVert A\,d \rVert$ over all unit flows.

## What to submit

- $\sigma_1$ in the top box and $\sigma_2$ in the bottom box.
- $v_1$: a unit flow with $\lVert A\,v_1 \rVert = \sigma_1$, its $u$ entry in the top box. Either sign passes.
- $A\,v_1$: the three readings for that flow, pixel 1 in the top box. Either sign passes.

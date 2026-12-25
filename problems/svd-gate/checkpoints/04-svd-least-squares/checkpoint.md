---
title: "Homogeneous least squares: the flow a window reads weakest"
kind: answer
skills: [homogeneous-least-squares]
fields: [d, miss]
up_to_d: sign
up_to_miss: sign
label_d: "$d$: the unit flow with the smallest $\lVert B\,d \rVert$, for $B = {{ B | tex }}$. Its $u$ entry in the top box; type a root as `3/sqrt(19)`"
label_miss: "$B\,d$ for that unit flow: the readings of the three pixels, pixel 1 in the top box"
---
The tracker has a second window, on another point of the image:

$$
B = {{ B | tex }}
$$

![Your second window. The arrow on a pixel is its gradient, and the two numbers under it are $(I_x, I_y)$.](figure:window_b)

For a flow $d$ the three pixels of this window read $B\,d$.

## What to submit

- $d$: the unit flow with the smallest $\lVert B\,d \rVert$, its $u$ entry in the top box. Either sign passes.
- $B\,d$: the three readings for that flow, pixel 1 in the top box. Either sign passes.

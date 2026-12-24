---
title: "Least squares: the flow of one frame"
kind: answer
skills: [least-squares]
fields: [flow, e, sse]
label_flow: "The least-squares flow $f = (u, v)$ of $A\,f \approx b$ for $A = {{ win.A | tex }}$ and $b = {{ k1.b | tex }}$: $u$ in the top box, $v$ in the bottom box"
label_e: "The leftovers $e = b - A\,f$ of that flow: pixel 1 in the top box, pixel 3 in the bottom box"
label_sse: "The sum of the squares of those three leftovers"
---
Here is your window. In frame 1 its three pixels read $I_t = ({{ k1.it_list }})$, so $A\,f \approx b$ with

$$
A = {{ win.A | tex }} \qquad b = {{ k1.b | tex }}
$$

![Left: your window. Each pixel is shaded the way its brightness grows, the arrow is its gradient, and the two numbers under it are $(I_x, I_y)$. Right: the lines of the three pixels in frame 1, each with the number of its pixel.](figure:first_frame)

## What to submit

- The **least-squares flow** $f = (u, v)$ of frame 1, the flow with the smallest sum of squared leftovers: $u$ in the top box, $v$ in the bottom box.
- The three **leftovers** of that flow, $e = b - A\,f$: pixel 1 in the top box, pixel 3 in the bottom box.
- The **sum of the squares** of those three leftovers: one number.

---
title: "Least squares: the flow of one frame"
kind: answer
skills: [least-squares]
fields: [flow, e, sse]
label_flow: "The least-squares flow $f = (u, v)$ of $A\,f \approx b$ for $A = {{ win.A | tex }}$ and $b = {{ k1.b | tex }}$: $u$ in the top box, $v$ in the bottom box"
label_e: "The leftovers $e = b - A\,f$ of that flow: pixel 1 in the top box, pixel 3 in the bottom box"
label_sse: "The sum of the squares of those three leftovers"
---
Here is your window. The tracker has measured the gradients of its three pixels, and how much brighter each pixel is in frame 1 than in the frame before:

{% for q in k1.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Left: your window. Each pixel is shaded the way its brightness grows, the arrow is its gradient, and the two numbers under it are $(I_x, I_y)$. Right: the lines of the three pixels in frame 1, each with the number of its pixel. No point lies on all three.](figure:first_frame)

The three equations together are $A\,f \approx b$:

$$
A = {{ win.A | tex }} \qquad b = {{ k1.b | tex }}
$$

## What to submit

- The **least-squares flow** $f = (u, v)$ of this frame: the flow that makes the sum of the squared leftovers as small as it can be. Put $u$ in the top box and $v$ in the bottom box.
- The three **leftovers** of that flow, $e = b - A\,f$, measured minus fitted: pixel 1 in the top box, pixel 3 in the bottom box.
- The **sum of the squares** of those three leftovers: one number.

All three must be exact. Type a fraction as it is, for example `-13/11`. The checkpoint passes when all three are right.

---
title: "QR: a frame through the factors"
kind: answer
skills: [qr-least-squares]
fields: [c, flow, left]
label_c: "The amounts $c_1$ and $c_2$ of the columns of $Q = {{ k3.Q | tex }}$ in the fitted part $p = c_1\,q_1 + c_2\,q_2$ of $b = {{ k3.b | tex }}$: $c_1$ in the top box, $c_2$ in the bottom box"
label_flow: "The least-squares flow $f = (u, v)$ of frame 3, for the window $A = Q\,R$ with $R = {{ k3.R | tex }}$: $u$ in the top box, $v$ in the bottom box"
label_left: "The sum of the squared leftovers of that flow"
---
A tracker does not solve the normal equations again for every frame. When the window is made, it factors the gradient matrix once, $A = Q\,R$, by the Gram–Schmidt process on the columns of $A$, the first column first. $Q$ has orthonormal columns $q_1$ and $q_2$, and $R$ is upper triangular. For your window:

$$
Q = {{ k3.Q | tex }} \qquad R = {{ k3.R | tex }}
$$

From then on it works with these two factors. In frame 3 the three pixels read $I_t = ({{ k3.it_list }})$, so

$$
b = {{ k3.b | tex }}
$$

![The lines of the three pixels in frame 3, each with the number of its pixel.](figure:third_frame)

## What to submit

- The fitted part of $b$ is a mix of the two columns of $Q$, $p = c_1\,q_1 + c_2\,q_2$. Give the two **amounts** of this mix: $c_1$ in the top box, $c_2$ in the bottom box.
- The **least-squares flow** $f = (u, v)$ of frame 3: $u$ in the top box, $v$ in the bottom box.
- The **sum of the squared leftovers** of that flow: one number.

All three must be exact. The checkpoint passes when all three are right.

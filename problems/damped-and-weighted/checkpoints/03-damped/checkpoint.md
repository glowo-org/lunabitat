---
title: A healthy window, damped
kind: answer
fields: [flow, sse_plain, sse_damped]
label_flow: "The damped flow of your first window for $\lambda = {{ k3.lam }}$, every pixel counting once: $u$ in the top box, $v$ in the bottom box"
label_sse_plain: "The sum of the squared leftovers of the plain least-squares flow $f = {{ k3.plain_pair }}$ at the three pixels"
label_sse_damped: "The sum of the squared leftovers of your damped flow at the three pixels: only $e = b - A\,f$, without $\lambda\,(u^2 + v^2)$"
---
The tracker uses the damped formula for every window, because it cannot know which ones lie on an edge:

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

So a window that could decide without help is damped too. In this step you measure what that costs.

## Back to the first window

Here is the window of checkpoint 1 again. This time every pixel counts once.

{% for q in k3.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![The three lines of your first window in the plane of flows, each with the number of its pixel.](figure:corner_lines)

Its lines cross, so plain least squares has one answer:

$$
A^\top A = {{ k3.N0 | tex }} \qquad A^\top b = {{ k3.r0 | tex }} \qquad f = {{ k3.plain | tex }}
$$

No other flow has a smaller sum of squared leftovers. The damped flow is another flow, so it fits the three pixels worse. How much worse?

## An example

Take the example of checkpoint 1 again, the equations $u = 2$, $v = 1$ and $u + v = 5$. Its plain flow $\left(\tfrac{8}{3},\ \tfrac{5}{3}\right)$ leaves $-\tfrac{2}{3}$, $-\tfrac{2}{3}$ and $\tfrac{2}{3}$. The squares add up to $\tfrac{4}{3}$. Now damp it with $\lambda = 1$:

$$
\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix} f = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{15}{8} \\[0.35em] \tfrac{11}{8} \end{bmatrix}
$$

This flow leaves $2 - \tfrac{15}{8} = \tfrac{1}{8}$, then $1 - \tfrac{11}{8} = -\tfrac{3}{8}$, then $5 - \tfrac{26}{8} = \tfrac{14}{8}$. The squares add up to $\tfrac{103}{32}$, a little more than 3.

## What to submit

For your window, with every weight 1:

- The damped flow for $\lambda = {{ k3.lam }}$: $u$ in the top box, $v$ in the bottom box.
- The sum of the squared leftovers of the plain flow $f = {{ k3.plain_pair }}$: one number.
- The sum of the squared leftovers of your damped flow: one number. You may type the sum itself, such as `(1/8)^2 + (3/8)^2 + (14/8)^2`.

A leftover is $e_i = b_i - (I_x\,u + I_y\,v)$ at one of the three real pixels. The made-up pixels are not part of these sums.

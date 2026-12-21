---
title: A healthy window, damped
kind: answer
fields: [flow, sse_plain, sse_damped]
label_flow: "The damped flow of your first window for $\lambda = {{ k3.lam }}$, every pixel counting once: $u$ in the top box, $v$ in the bottom box"
label_sse_plain: "The sum of the squared leftovers of the plain least-squares flow $f = {{ k3.plain_pair }}$ at the three pixels"
label_sse_damped: "The sum of the squared leftovers of your damped flow at the three pixels: only $e = b - A\,f$, without $\lambda\,(u^2 + v^2)$"
---
## Back to the first window

Here is the window of checkpoint 1 again. This time no pixel is special: every pixel counts once.

{% for q in k3.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![The three lines of your first window in the plane of flows, each with the number of its pixel. All three count the same now.](figure:corner_lines)

Its lines cross, so the data can decide, and plain least squares has one answer. You saw the plain sums after checkpoint 1:

$$
A^\top A = {{ k3.N0 | tex }} \qquad A^\top b = {{ k3.r0 | tex }} \qquad f = {{ k3.plain | tex }}
$$

## Why damp a window that works?

There are two reasons.

The first is that the tracker cannot sort its windows into healthy ones and edges. Most windows are something in between. So it uses one formula for all of them, and that formula has the $\lambda$ in it:

$$
(A^\top A + \lambda I)\,f = A^\top b
$$

The second is that a window which can decide may still decide badly. If its gradients point nearly the same way, its lines are nearly parallel. They do cross, but a little noise in one $I_t$ moves the crossing a long way. The made-up pixels of damping hold the flow back, and it follows the noise less.

Nothing is free. The plain least-squares flow has the smallest sum of squared leftovers that any flow can have. The damped flow is another flow, so it fits the three pixels worse. In this checkpoint you measure how much worse.

## An example

Take the window of checkpoint 1's example again: the equations $u = 2$, $v = 1$ and $u + v = 5$, with $A^\top A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$ and $A^\top b = (7, 6)$. Its plain flow is $\left(\tfrac{8}{3},\ \tfrac{5}{3}\right)$, and it leaves the leftovers $-\tfrac{2}{3}$, $-\tfrac{2}{3}$ and $\tfrac{2}{3}$. Their squares add up to $\tfrac{4}{3}$.

Damp it with $\lambda = 1$:

$$
\begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix} f = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{15}{8} \\[0.35em] \tfrac{11}{8} \end{bmatrix}
$$

The leftovers of this flow are $2 - \tfrac{15}{8} = \tfrac{1}{8}$, then $1 - \tfrac{11}{8} = -\tfrac{3}{8}$, then $5 - \tfrac{26}{8} = \tfrac{14}{8}$. Their squares add up to $\tfrac{1 + 9 + 196}{64} = \tfrac{103}{32}$, a little more than 3. The fit got worse: from $\tfrac{4}{3}$ to $\tfrac{103}{32}$.

## Task

For your window, with every weight 1:

1. Find the damped flow for $\lambda = {{ k3.lam }}$.
2. Find the sum of the squared leftovers of the plain flow $f = {{ k3.plain_pair }}$.
3. Find the sum of the squared leftovers of your damped flow.

A leftover is $e_i = b_i - (I_x\,u + I_y\,v)$ at one of the three real pixels. The made-up pixels are not part of these sums.

## What to submit

- The damped flow: $u$ in the top box, $v$ in the bottom box.
- The sum of squares of the plain flow: one number.
- The sum of squares of the damped flow: one number. You may type the sum itself, such as `(1/8)^2 + (3/8)^2 + (14/8)^2`.

The checkpoint passes when all three are right.

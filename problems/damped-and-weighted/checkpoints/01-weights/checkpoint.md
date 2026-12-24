---
title: Some pixels count more
kind: answer
fields: [N, r, flow]
label_N: "$A^\top W A$ for your window, with the weight ${{ k1.w }}$ on pixel {{ k1.heavy_no }} and the weight 1 on the other two: two rows of two boxes"
label_r: "$A^\top W b$ with the same weights: the first entry in the top box, the second in the bottom box"
label_flow: "The weighted least-squares flow $f = (u, v)$ of your window: $u$ in the top box, $v$ in the bottom box"
---
The pixel in the centre of a window lies under the tracked point. A neighbour may already lie on another object, which moves another way. So the tracker trusts the centre more, and in this step you make it count more. First, what does a single pixel say?

## One pixel, one line

A pixel has three numbers. $I_x$ says how fast the brightness grows to the right at that pixel, and $I_y$ how fast it grows downwards. Together they are the **gradient** $g = (I_x, I_y)$ of the pixel. $I_t$ says how much brighter the pixel is in the second frame than in the first.

Say $I_x = 5$ and $I_y = 2$, and the window moves by $(u, v)$. The pixel now shows what was $u$ pixels to its left and $v$ pixels above it. That place was darker by $5u + 2v$, so $I_t = -(5u + 2v)$. In the same way every pixel gives the equation

$$
I_x\,u + I_y\,v = -I_t
$$

In the plane of all flows this is a line, and every flow on the line explains the pixel equally well.

## Your three pixels

{% for q in k1.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![The three lines of your window in the plane of flows, each with the number of its pixel. The thick line belongs to pixel {{ k1.heavy_no }}. No point lies on all three lines.](figure:corner_heavy)

There is noise in every $I_t$, so no flow satisfies all three. Write them as $A\,f \approx b$. Row $i$ of $A$ is the gradient of pixel $i$, and $b_i$ is its $-I_t$:

$$
A = {{ k1.A | tex }} \qquad b = {{ k1.b | tex }}
$$

Plain least squares solves the normal equations $A^\top A\,f = A^\top b$. It treats the three pixels alike.

<!-- page -->

## Counting a pixel twice

Pixel {{ k1.heavy_no }} is the centre of your window, so its equation should **count more** in the fit. How do you make an equation count twice? Write it down twice.

![An example, the window with the equations $u = 2$, $v = 1$ and $u + v = 5$: the gradients on the left of the bar, $b$ on the right. To count pixel 3 twice, its row is written twice.](figure:twice_cells)

The longer system is solved by plain least squares. Every entry of $A^\top A$ and of $A^\top b$ is a sum with one term for each row, and the row that is written twice puts its term in twice. So you do not need the longer system. Multiply the term of pixel $i$ by its **weight** $w_i$, on both sides:

$$
A^\top W A = \sum_i w_i\,g_i\,g_i^\top \qquad A^\top W b = \sum_i w_i\,b_i\,g_i
$$

Here $W$ is the matrix with the weights on its diagonal, and $g_i$ is the gradient of pixel $i$ as a column. The weighted flow solves

$$
A^\top W A\,f = A^\top W b
$$

It makes $\sum_i w_i\,e_i^2$ as small as it can be, where $e = b - A\,f$ are the leftovers, measured minus fitted.

In the example, the term of pixel 3 is a matrix of four ones on the left and $5 \cdot (1, 1)$ on the right. Counting it twice adds each of them once more:

$$
A^\top A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{8}{3} \\[0.35em] \tfrac{5}{3} \end{bmatrix}
$$

$$
A^\top W A = \begin{bmatrix} 3 & 2 \\ 2 & 3 \end{bmatrix} \qquad A^\top W b = \begin{bmatrix} 12 \\ 11 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{14}{5} \\[0.35em] \tfrac{9}{5} \end{bmatrix}
$$

## What to submit

In your window, pixel {{ k1.heavy_no }} counts {{ k1.times }}: its weight is ${{ k1.w }}$. The other two pixels have the weight 1.

- $A^\top W A$, entry by entry as you would write it on paper.
- $A^\top W b$: its first entry in the top box.
- The weighted least-squares flow $f$: $u$ in the top box, $v$ in the bottom box.

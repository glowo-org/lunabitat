---
title: Some pixels count more
kind: answer
fields: [N, r, flow]
label_N: "$A^\top W A$ for your window, with the weight ${{ k1.w }}$ on pixel {{ k1.heavy_no }} and the weight 1 on the other two: two rows of two boxes"
label_r: "$A^\top W b$ with the same weights: the first entry in the top box, the second in the bottom box"
label_flow: "The weighted least-squares flow $f = (u, v)$ of your window: $u$ in the top box, $v$ in the bottom box"
---
## One pixel, one line

A window of the first frame has moved to a new place in the second frame. How far? Ask a single pixel first.

Suppose that around this pixel the brightness grows by 5 for every pixel to the right and by 2 for every pixel downwards: $I_x = 5$ and $I_y = 2$. Now the pattern moves by $(u, v)$. After the move, the pixel shows what was $u$ pixels to its left and $v$ pixels above it. That place was darker by $5u + 2v$. So the pixel gets darker by that much:

$$
I_t = -(I_x\,u + I_y\,v)
$$

Say the pixel is 10 darker in the second frame, $I_t = -10$. Then the flow has to satisfy $5u + 2v = 10$.

![The flows that the pixel of the example accepts are the points of the line $5u + 2v = 10$. Three of them are drawn as arrows. Remember that $v$ grows downwards.](figure:one_line)

That is one equation for two unknowns. In the plane of all flows it is a line. Every flow on the line explains this pixel equally well, and one pixel cannot say which of them is right.

## Three pixels

So the tracker asks every pixel of the window. Your window has three:

{% for q in k1.pixels -%}
- pixel {{ q.no }}: $I_x = {{ q.ix }}$, $I_y = {{ q.iy }}$, $I_t = {{ q.it }}$, so ${{ q.eq }}${{ ";" if not loop.last else "." }}
{% endfor %}
![The three lines of your window in the plane of flows, each with the number of its pixel. The thick line belongs to pixel {{ k1.heavy_no }}. No point lies on all three lines.](figure:corner_heavy)

Three equations for two unknowns, and noise in every $I_t$: no flow satisfies all three. You know what to do. Write the equations as $A\,f \approx b$, with one row for each pixel:

$$
A = {{ k1.A | tex }} \qquad b = {{ k1.b | tex }}
$$

Plain least squares would now solve the normal equations $A^\top A\,f = A^\top b$. It treats the three pixels alike.

<!-- page -->

## Counting a pixel twice

The tracker does not want to treat them alike. Pixel {{ k1.heavy_no }} is the centre of your window, the pixel under the tracked point. The other two are neighbours. A neighbour may already lie on another object, which moves another way. So the tracker trusts the centre more, and it wants the equation of the centre to **count more** in the fit.

How do you make an equation count twice? Write it down twice.

![The window of the example below as a system: the gradients on the left of the bar, $b$ on the right. To count pixel 3 twice, its row is written twice. The result is a plain least-squares problem with four equations.](figure:twice_cells)

Nothing else changes: the longer system is solved by plain least squares. Now look at what its normal equations hold. Every entry of $A^\top A$ and of $A^\top b$ is a sum with one term for each row. The row that is written twice puts its term in twice. So you do not need the longer system. You multiply the terms of that pixel by 2.

The same works for any weight. Give pixel $i$ the weight $w_i$, and put the weights on the diagonal of a matrix $W$. Then

$$
A^\top W A\,f = A^\top W b
$$

In words: build the sums of the normal equations as always, but multiply the term of pixel $i$ by $w_i$, **on both sides**:

$$
A^\top W A = \sum_i w_i\,g_i\,g_i^\top \qquad A^\top W b = \sum_i w_i\,b_i\,g_i
$$

Here $g_i$ is the gradient of pixel $i$, written as a column. The flow that solves these equations makes the weighted sum of squared leftovers, $\sum_i w_i\,e_i^2$, as small as it can be. A leftover at a heavy pixel costs more, so the fit keeps it smaller.

## An example

Take a window with the gradients $(1, 0)$, $(0, 1)$ and $(1, 1)$ and with $b = (2, 1, 5)$. Its three equations are $u = 2$, $v = 1$ and $u + v = 5$. With every weight 1:

$$
A^\top A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 7 \\ 6 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{8}{3} \\[0.35em] \tfrac{5}{3} \end{bmatrix}
$$

Now count pixel 3 twice. Its gradient is $(1, 1)$, so its term in $A^\top A$ is a matrix of four ones, and its term in $A^\top b$ is $5 \cdot (1, 1)$. Add each of them once more:

$$
A^\top W A = \begin{bmatrix} 3 & 2 \\ 2 & 3 \end{bmatrix} \qquad A^\top W b = \begin{bmatrix} 12 \\ 11 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{14}{5} \\[0.35em] \tfrac{9}{5} \end{bmatrix}
$$

![The example in the plane of flows. The ring is the flow with every weight 1. The dot is the flow when pixel 3, the thick line, counts twice. The thin green path shows where the flow goes as that weight grows further.](figure:weight_example)

The flow has moved towards the line of pixel 3. Check it with the leftover of that pixel, $5 - (u + v)$: it was $\tfrac{2}{3}$, and it is $\tfrac{2}{5}$ now.

## Task

In your window, pixel {{ k1.heavy_no }} counts {{ k1.times }}: its weight is ${{ k1.w }}$. The other two pixels have the weight 1.

1. Compute the matrix $A^\top W A$.
2. Compute the vector $A^\top W b$.
3. Solve for the weighted least-squares flow $f = (u, v)$.

## What to submit

- $A^\top W A$: two rows of two boxes, entry by entry as you would write it on paper.
- $A^\top W b$: its first entry in the top box.
- The flow: $u$ in the top box, $v$ in the bottom box. Type a fraction as a fraction, such as `-9/11`. Do not round.

The checkpoint passes when all three are right. The form marks each of them on its own, so you can see where a slip is.

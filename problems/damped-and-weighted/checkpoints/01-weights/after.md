## Your weighted flow

The term of pixel {{ k1.heavy_no }} comes in {{ k1.times }}. In the top left entry, for example, the sum is ${{ k1.n11_work }} = {{ k1.N[0][0] }}$. All together:

$$
A^\top W A = {{ k1.N | tex }} \qquad A^\top W b = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

Another way to the same numbers starts from the plain sums, in which every pixel counts once:

$$
A^\top A = {{ k1.N0 | tex }} \qquad A^\top b = {{ k1.r0 | tex }}
$$

Pixel {{ k1.heavy_no }} has to come in {{ k1.more }} more time{{ "s" if k1.more > 1 else "" }}. Its gradient is $g = ({{ k1.heavy_g | join(',\\ ') }})$, and its $b$ is ${{ k1.heavy_b }}$. So you add ${{ k1.more_g }}$ to the matrix and ${{ k1.more_b }}$ to the right-hand side:

$$
{{ k1.more_g }} = {{ k1.extra | tex }} \qquad {{ k1.more_b }} = {{ k1.extra_r | tex }}
$$

With every weight 1, the plain sums give the flow ${{ k1.plain_pair }}$. That is the ring in the picture. Your weight moved it to ${{ k1.flow_pair }}$.

![Your window again. The ring is the flow with every weight 1, the dot is your flow. The green path shows the flow as the weight of pixel {{ k1.heavy_no }} grows from 1 without end. It ends on the thick line, at the gray ring.](figure:corner_pull)

Look at the leftovers $e = b - A\,f$ of your flow: ${{ k1.left_weighted | join('$, $') }}$.

At pixel {{ k1.heavy_no }} the leftover is ${{ k1.heavy_left_weighted }}$. With every weight 1 it was ${{ k1.heavy_left_plain }}$, so it is smaller in size now. In return, the other two pixels fit worse: the squares of their leftovers add up to more than before. The plain sum of squares, $\sum_i e_i^2$, can only go up when you leave the plain flow. The weighted sum, $\sum_i w_i\,e_i^2 = {{ k1.wsum_weighted_work }} = {{ k1.wsum_weighted }}$, is the one that your flow makes smallest.

<!-- page -->

## What a weight is

- **A weight is a dial.** At 0 the pixel is not in the window at all. At 1 it is one pixel among three. Turn the weight up, and the flow walks along the green path towards the line of that pixel. With a very large weight the flow lies on that line, and the other two pixels only choose the place on it: ${{ k1.limit_pair }}$ for your window.
- **Only the ratios count.** Multiply every weight by the same number, and both sides of $A^\top W A\,f = A^\top W b$ are multiplied by it. The flow does not change. So it does not matter whether the weights of a window add up to 1.
- **A weight scales an equation.** Multiply the equation of pixel {{ k1.heavy_no }} by a number $s$ on both sides. In the plane of flows nothing happens: it is the same line. But its leftover is now $s$ times as large, and its square $s^2$ times as large. So scaling a row by $s$ gives it the weight $s^2$. To give a pixel the weight $w$, scale its row by $\sqrt{w}$: for you by ${{ k1.root }}$.

The last point is how code does it. It has a plain least-squares solver, and it hands that solver the scaled rows:

```python
s = np.sqrt(w)                                    # one weight for each row
f = np.linalg.lstsq(A * s[:, None], b * s, rcond=None)[0]
```

Many trackers take the weights from a Gaussian centred on the window. These weights fall off smoothly from the centre, as the numbers of *Gaussian Kernel* do. Others count every pixel once.

## Two slips to avoid

- **The weight on one side only.** $A^\top W A\,f = A^\top b$ is the fit of another window: one in which the $b$ of pixel {{ k1.heavy_no }} is divided by ${{ k1.w }}$. Its line has moved. For your window it gives {{ k1.one_side_flow }}. The weight belongs to the whole equation of the pixel, so it goes into both sums.
- **The row scaled by $w$.** Multiply the row of pixel {{ k1.heavy_no }} by ${{ k1.w }}$, not by ${{ k1.root }}$, and the pixel gets the weight ${{ k1.square }}$. The flow would be {{ k1.squared_flow }}.

## Next

Your three pixels had gradients in three directions, so their lines crossed, and a weight only had to settle a small disagreement. The next window sits on a straight edge. Its lines do not cross at all.

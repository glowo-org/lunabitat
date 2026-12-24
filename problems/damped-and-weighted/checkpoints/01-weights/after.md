## A weight goes into both sums

The term of pixel {{ k1.heavy_no }} comes in {{ k1.times }}, on both sides. In the top left entry, for example, the sum is ${{ k1.n11_work }} = {{ k1.N[0][0] }}$. All together:

$$
A^\top W A = {{ k1.N | tex }} \qquad A^\top W b = {{ k1.r | tex }} \qquad f = {{ k1.flow | tex }}
$$

![Your window again. The ring is the flow with every weight 1, the dot is your flow. The green path shows the flow as the weight of pixel {{ k1.heavy_no }} grows from 1 without end: it ends on the thick line, at the gray ring.](figure:corner_pull)

The weight pulls the flow from ${{ k1.plain_pair }}$ towards the line of pixel {{ k1.heavy_no }}. The leftover of that pixel was ${{ k1.heavy_left_plain }}$ with every weight 1, and it is ${{ k1.heavy_left_weighted }}$ now. In return, the other two pixels together fit worse.

The slip is to put the weight on one side only. $A^\top W A\,f = A^\top b$ is the fit of another window, in which the $b$ of pixel {{ k1.heavy_no }} is divided by ${{ k1.w }}$. With your numbers it gives {{ k1.one_side_flow }}.

## The same weight as a scaled row

Multiply the equation of a pixel by a number $s$, on both sides. Its line stays where it is, but its leftover becomes $s$ times as large, and the square of the leftover $s^2$ times. So a row scaled by $s$ has the weight $s^2$. To give pixel {{ k1.heavy_no }} the weight ${{ k1.w }}$, scale its row by ${{ k1.root }}$, not by ${{ k1.w }}$.

Code does it this way: it hands the scaled rows to a plain least-squares solver, such as `np.linalg.lstsq`.

## Next

Your three lines crossed, and the weight only had to settle a small disagreement. The next window sits on a straight edge. Its lines do not cross at all.

## The further out, the more a point decides

The columns of $A$ are $x$ and the column of ones, $\mathbf{1}$. Make them orthogonal: subtract the mean $\bar{x}$ from every $x_i$. The **centred** column $c$, with $c_i = x_i - \bar{x}$, adds up to zero, so it is orthogonal to $\mathbf{1}$, and the plane is the same. Now you may project onto each column and add. With $S = c^\top c$ and $n$ points:

$$
P = \frac{\mathbf{1}\,\mathbf{1}^\top}{n} + \frac{c\,c^\top}{S} \qquad\text{so}\qquad P_{ii} = \frac{1}{n} + \frac{c_i^2}{S}
$$

The leverage grows with the square of the distance from the mean. Your mean is $\bar{x} = {{ k4.mean }}$, so $c = ({{ k4.c | join(',\\ ') }})$ and $S = {{ k4.S }}$:

$$
\begin{aligned} {% for r in k4.rows %}x_{{ r.no }} = {{ r.x }}: \quad & \tfrac{1}{4} + {{ r.share }} = {{ r.lev }}{{ " \\\\[0.6em] " if not loop.last }}{% endfor %} \end{aligned}
$$

Leverages always add up to the number of unknowns, here 2. Point {{ k4.far_no }} alone has ${{ k4.lev_far }}$, and the other three share the rest.

## A far point hides its own mistake

When only the row of point {{ k4.far_no }} moves, $p = P\,b$ changes by ${{ k4.slip }}$ times **column {{ k4.far_no }}** of $P$:

$$
{{ k4.delta_factor }}{{ k4.column | tex }} = {{ k4.move | tex }}
$$

![Point {{ k4.far_no }} moves from the ring to the dot, and the fitted line turns from the gray one to the green one. The numbers say how far it moves at each of your four x-positions.](figure:two_lines)

The common slip is to use the diagonal here. It says what each point does to its own fitted row; the column says what one point does to all four.

Point {{ k4.far_no }} moved by ${{ k4.slip }}$, and the line followed it by ${{ k4.move_far }}$. So its leftover changed by only ${{ k4.hidden }}$. Look for bad points by the size of their leftovers, and this one hardly shows. That is why *Robust Line Fitting* does not trust a fit through all the points: it fits a line through a few at a time and counts how many of the others agree.

You never used the $y_i$ of your points. $P$ knows where you measured, not what you measured, and that is enough to say which measurement the fit will follow.

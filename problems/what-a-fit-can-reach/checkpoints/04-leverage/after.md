## Your leverages

Your x-positions have the mean $\bar{x} = {{ k4.mean }}$, so $c = ({{ k4.c | join(',\\ ') }})$ and $S = {{ k4.S_work }} = {{ k4.S }}$.

{% for r in k4.rows -%}
- point {{ r.no }}, at $x = {{ r.x }}$: $\tfrac{1}{4} + {{ r.share }} = {{ r.lev }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Your $P$. The diagonal (blue) holds the four leverages. The purple box is the column of $P$ that belongs to point {{ k4.far_no }}: it says how far the four fitted rows move when the row of that point moves by one pixel.](figure:hat_cells)

The row of point {{ k4.far_no }} moves by ${{ k4.slip }}$, so the four fitted rows move by ${{ k4.slip }}$ times that column of $P$:

$$
{{ k4.delta_factor }}{{ k4.column | tex }} = {{ k4.move | tex }}
$$

![Your points. Point {{ k4.far_no }} moves from the ring to the dot. The fitted line turns from the gray one to the green one, and the numbers say how far it moves at each of your four x-positions. The two lines cross at $x = {{ k4.pivot }}$.](figure:two_lines)

Did you notice what you never used? The rows $y_i$ of your points. The leverages and the moves follow from the x-positions $x_i$ alone. $P$ depends on where you measured, not on what you measured.

<!-- page -->

## What a leverage tells you

- **It lies between $\tfrac{1}{n}$ and 1.** A point at the mean $\bar{x}$ has $c_i = 0$ and the smallest leverage there is, $\tfrac{1}{n}$. The further a point lies from the mean, the larger $c_i^2$ and the larger its leverage.
- **The leverages add up to the number of unknowns.** A line has two, a slope and an intercept, and yours add up to ${{ k4.sum_work }} = 2$. So four points have $\tfrac{1}{2}$ each on average. Your point {{ k4.far_no }} has ${{ k4.lev_far }}$, and little is left for the other three.
- **A point with a large leverage hides its own mistake.** The row of point {{ k4.far_no }} moved by ${{ k4.slip }}$, and the line went along by ${{ k4.move_far }}$ there. The leftover of that point changed by the rest only, ${{ k4.hidden }}$. Look for bad points by the size of their leftovers, and this one hardly shows. The line turned instead, and that shows up as leftovers at the good points.

This is why one bad point far from the others ruins a least-squares line, and why *Robust Line Fitting* does not trust the leftovers of a fit through all the points. It fits a line through a few points at a time and counts how many of the others agree.

## Two slips to avoid

- **The diagonal for the column.** The moves are the slip times the column of $P$ that belongs to point {{ k4.far_no }}, not the slip times each point's own leverage. The diagonal entry says how far the line moves at the point itself. The whole column of $P$ says how far it moves at every point.
- **Adding without centring.** $\tfrac{1}{4} + \frac{x_i\,x_j}{x^\top x}$ adds the projections onto $\mathbf{1}$ and onto $x$, two columns that are not orthogonal. It is the slip of checkpoint 2 again. For your point {{ k4.far_no }} it gives ${{ k4.uncentred }}$, not ${{ k4.lev_far }}${% if k4.uncentred_above %}. That is more than 1: the line would move further than the point that pulls it{% endif %}.

## Four lines to keep

- The fitted values are the projection of $b$ onto the plane of the columns: $p = P\,b$ with $P = A\,(A^\top A)^{-1} A^\top$. The leftover $b - p$ is orthogonal to every column.
- $P$ is made of the columns alone. It is symmetric, and twice is the same as once.
- With orthonormal columns, $P = Q\,Q^\top$, and the fit is the triangular system $R\,w = Q^\top b$.
- The diagonal of $P$ holds the leverages: how far the fit follows each measurement.

## What to practise next

- If Gram–Schmidt was slow in checkpoint 3, go back to *Six Numbers, One Rotation*.
- If the normal equations or the centring were not at hand, go back to *The Line Nobody Is On*.
- *Template Matching by ZNCC* removes the mean of every patch in code, the matrix $I - P$ of checkpoint 1.
- *Robust Line Fitting* is what to do about the far point when it is wrong.
- *When the Data Cannot Decide*, the next problem of this block: fits in which some equations count more than others, and fits that need help because the data leave a direction open.

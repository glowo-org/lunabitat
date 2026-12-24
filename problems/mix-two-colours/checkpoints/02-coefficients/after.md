## One way, and only one

The $x$ entries give one equation, and the $y$ entries give another:

$$
{{ eq_x }} \qquad {{ eq_y }}
$$

Together they give $a = {{ a }}$ and $b = {{ b }}$: {{ a | abs }} {{ "step" if a | abs == 1 else "steps" }} {{ "along" if a > 0 else "backwards along" }} $u$, then {{ b | abs }} {{ "step" if b | abs == 1 else "steps" }} {{ "along" if b > 0 else "backwards along" }} $v$, and you stand on $w$. Both equations hold both unknowns. That is why you cannot divide $w$ by $u$, entry by entry: it leaves out $v$.

![Your $w$ on the slanted grid of $u$ and $v$, and the walk there.{% if thin %} Your $u$ and $v$ lie almost on one line, so the cells are long and thin, but the lines still cross.{% endif %}](figure:your_address)

Look at the grid. Its lines go in two different directions, because $u$ and $v$ do not lie on one line. That gives you two facts, for every point of the plane.

- **Every point can be reached.** The grid covers the whole plane. A point between the lines only needs fractions.
- **Each point is reached in exactly one way.** A point has one place on the grid, so its two coefficients are an address for it.

All the points that $u$ and $v$ can reach, with any coefficients at all, are called their **span**. Here the span is the whole plane.

Now put $v$ on the line of $u$, and both facts fail. Every combination stays on that line: a point off the line cannot be reached at all, and a point on it can be reached in infinitely many ways.

![{% if carried == 'w' %}$w${% else %}The point $q = {{ carried_walk }}${% endif %} moves with the grid and keeps its address. Put $v$ on the line of $u$, and the whole grid falls onto that line.](figure:drag_the_arrows)

## Next

In the plane, two arrows were enough to reach every point. The next vectors have three entries.

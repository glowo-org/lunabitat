## One way, and only one

$a = {{ a }}$ and $b = {{ b }}$: {{ a | abs }} {{ "step" if a | abs == 1 else "steps" }} {{ "along" if a > 0 else "backwards along" }} $u$, then {{ b | abs }} {{ "step" if b | abs == 1 else "steps" }} {{ "along" if b > 0 else "backwards along" }} $v$, and you stand on $w$.

![Your $w$ on the slanted grid of $u$ and $v$, and the walk there.](figure:your_address)

Look at the grid. Its lines go in two different directions, because $u$ and $v$ do not lie on one line. That gives you two facts, for every point of the plane.

- **Every point can be reached.** The grid covers the whole plane. Whatever $w$ had been, the two equations would have a solution (with fractions, when $w$ lies between the lines). The span of $u$ and $v$ is the whole plane.
- **Each point is reached in exactly one way.** A point has one place on the grid, so its two coefficients are an address for it, as good as its $x$ and $y$.
{% if thin %}
Your $u$ and $v$ lie almost on one line, so the cells of the grid are long and thin. But the lines still cross, and that is enough for both facts.
{% endif %}
Now let $v$ be a multiple of $u$, so that both lie on one line. Then both facts fail. Every combination stays on that line: a point off the line cannot be reached at all, and a point on it can be reached in endlessly many ways. Try it:

![Drag the tips of $u$ and $v$. {% if carried == 'w' %}The point $w$ keeps its address on the grid, $a = {{ a }}$ and $b = {{ b }}$.{% else %}The point $q = {{ carried_walk }}$ keeps its address on the grid. ($w$ is too far out for this view, but it would keep its address too.){% endif %} Put $v$ on the line of $u$, and the whole grid falls onto that line.](figure:drag_the_arrows)

## Vectors do not divide

You may want to find a coefficient by dividing $w$ by $u$, entry by entry. Here that gives ${{ div_x }}$ from the $x$ entries and ${{ div_y }}$ from the $y$ entries: two different numbers, and neither of them uses $v$.

![The dashed line holds all the multiples of $u$. Dividing the $x$ entries finds the multiple straight above or below $w$. Dividing the $y$ entries finds the one level with $w$. Neither of them is $w$.](figure:no_division)

Each division asks how many times $u$ fits into $w$ along one axis only. One vector never divides another. Instead, do what you did: use all the entries at once, as equations that share their unknowns.

## Next

In the plane, two arrows were enough to reach every point. The next vectors have three entries.

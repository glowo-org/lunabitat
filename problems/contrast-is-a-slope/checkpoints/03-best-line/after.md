## A point and a slope make a line

The slope at $x_1 = {{ x1 }}$ is $m = {{ show.m1 }}$, and the curve turns ${{ x1 }}$ into ${{ show.f1 }}$. The line must do the same, and that leaves one choice for $b$:

$$
{{ show.m1 }} \cdot {{ x1 }} + b = {{ show.f1 }} \quad\Longrightarrow\quad b = {{ show.b }}
$$

![Your curve and its tangent at $x_1 = {{ x1 }}$ (green). At $x = 0$ the line is at the height $b$.](figure:best_line)

For greys near ${{ x1 }}$, the two sliders at $m = {{ show.m1 }}$ and $b = {{ show.b }}$ do nearly what your curve does. Far from it, they do not.

Look at what each slider does to two close greys. $b$ is added to both, so it does not change their difference. $m$ multiplies their difference, as a slope does. So what the slider calls contrast is a slope.

## The height at 0

The slip is to take the height of the curve at ${{ x1 }}$, which is ${{ show.f1 }}$, for $b$. But $b$ is the height of the line at $x = 0$. From there to ${{ x1 }}$ the line still climbs by ${{ show.m1 }} \cdot {{ x1 }} = {{ show.climb }}$, and you have to take that away.

## Next

Every grey of your curve has a contrast of its own. Where is it exactly the one you want?

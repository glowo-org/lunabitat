## In the valley, or at an end

In the valley and on the hump, the slope is 0. The ${{ D }}$ below the line stays as it is, so the top must be 0. That is a quadratic equation:

$$
L'(w) = {{ four.slope }} = 0 \quad\Longrightarrow\quad w = {{ four.formula }}
$$

So the two places are $w = {{ four.roots[0] }}$ and $w = {{ four.roots[1] }}$.

{% if four.valley_right -%}
Between the two the slope is negative, and outside them it is positive. So at $w = {{ four.valley }}$ the loss stops falling: that is the valley. The hump is at $w = {{ four.hump }}$.
{%- else -%}
Between the two the slope is positive, and outside them it is negative. So at $w = {{ four.valley }}$ the loss stops falling: that is the valley. The hump is at $w = {{ four.hump }}$.
{%- endif %}

The lowest loss of a range is in the valley or at one of its two ends:

$$
\begin{array}{r|ccc} & \text{lower end} & \text{valley} & \text{upper end} \\ \hline \text{narrow range} & {{ four.narrow[0] }} & \mathbf{ {{- four.in_valley -}} } & {{ four.narrow[1] }} \\ \text{wide range} & {% if four.low_end %}\mathbf{ {{- four.wide[0] -}} }{% else %}{{ four.wide[0] }}{% endif %} & {{ four.in_valley }} & {% if four.low_end %}{{ four.wide[1] }}{% else %}\mathbf{ {{- four.wide[1] -}} }{% endif %} \end{array}
$$

![The loss over the wide range. Green: the valley, the hump, and the lowest loss of each range. Orange: where your weight is now.](figure:whole_curve)

So the wide range is worth something: it brings the loss from ${{ four.in_valley }}$ down to ${{ four.lowest }}$. But training in small steps would not find that place. It starts at $w = {{ w0 }}$ and walks downhill, and so it ends in the valley. The hump lies between the valley and the better end.

The slip here is to do the same as this walk, and to stop at the valley. There the slope is 0, and close by every loss is higher. But this says nothing about an end that is far away.

If this checkpoint was harder than it should be, the practice problem for it is *When to Stop*.

## Next

The same curve, and one step of this walk.

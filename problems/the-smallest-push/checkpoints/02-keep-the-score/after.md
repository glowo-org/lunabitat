## Two effects, one sum

By the slopes, the first pixel changes the score by ${{ show.ga }} \cdot {{ show.da }} = {{ show.effect }}$. The second pixel has to undo this. Write $\Delta b$ for its change:

$$
{{ show.gb }} \cdot \Delta b = {{ show.undo }} \quad\Longrightarrow\quad \Delta b = \frac{ {{- show.undo -}} }{ {{- show.gb -}} } = {{ show.db }}
$$

It is the same for any two small changes $\Delta a$ and $\Delta b$. Each pixel has its own effect, and the effects add up:

$$
\text{change of } z \approx {{ show.both }} = \nabla z \cdot (\Delta a, \Delta b)
$$

This is a dot product: the gradient with the arrow of the changes.

![Green: every change of the two greys that, by the slopes, keeps the score. The wide pale band: the greys at which the score really is ${{ show.z0 }}$.](figure:level_line)

If $a$ changes twice as much, $b$ has to change twice as much too. So all the changes that keep the score lie on one straight line. The greys at which the score really is ${{ show.z0 }}$ lie on a curve, a **level line** of the score. Close to your photo, the two are almost the same. That is why you may count by the slopes, as long as the changes are small.

## Which slope goes below

The slip is to turn the fraction upside down. Ask which pixel matters more. {% if show.a_steeper -%}
Here it is the first one. So the second pixel has to change by more than ${{ show.da }}$ to undo what the first one did.
{%- else -%}
Here it is the second one. So it can undo what the first one did with a change smaller than ${{ show.da }}$.
{%- endif %}

## Next

Along the green line, nothing happens to the score. Now you want as much as possible to happen.

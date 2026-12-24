## The rank counts the equations that say something new

$$
R = {{ show.R | tex }}
$$

The number of pivots of $R$ is the **rank** of the matrix. Yours are in columns {{ show.pivot_columns }}, so your $A$ has rank 2.{% if swap %} Your first line has no $x$ in it, so two rows had to change places first.{% endif %}{% if mode == "parallel" %} Column 2 got no pivot: when row 1 cleared column 1, it cleared column 2 at the same time.{% endif %}

The last row is zero: one of the three equations said nothing new. You can check this on the lines themselves, entry by entry:

$$
l_3 = {{ show.dependency }}
$$

So when $l_1 \cdot p = 0$ and $l_2 \cdot p = 0$, then $l_3 \cdot p = 0$ follows. The third equation rules out nothing that the first two allow. Of the three equations only two are **independent**, and that is what the rank counts. You cannot see it by looking at $A$.

## The same solutions, easier to read

Read the first two rows of $R$ as lines too, $r_1$ and $r_2$.

{% if mode == "meet" -%}
![Left: your three lines. Right: $r_1$ is a vertical line and $r_2$ a horizontal one, and they cross where your three lines meet.](figure:reduced_lines)
{%- else -%}
![Left: your three lines. Right: $r_1$ is the line through $(0, 0)$ that runs the same way as yours. No pixel is on $r_2 = (0, 0, 1)$, so it is not drawn.](figure:reduced_lines)
{%- endif %}

A point on all the old lines is also on every line that a row operation makes from them. And each operation can be undone by another one, so no new point comes in either. {% if mode == "meet" -%}
Your three lines became two simpler ones through the same point.
{%- else -%}
Your three lines became one line and the row $(0, 0, 1)$. For $p = (x, y, w)$ that row is the equation $w = 0$, and a pixel ends in 1: no pixel is on all three lines.
{%- endif %}

## Next

$R$ has the same solutions as $A$. The next checkpoint reads them off.

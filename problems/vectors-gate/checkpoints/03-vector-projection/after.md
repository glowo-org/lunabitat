## What the result shows

{% set X = side[0] -%}
{% set Y = side[1] -%}
{% set V = height_from -%}
Seen from ${{ X }}$, the side is the arrow $d = {{ Y }} - {{ X }} = ({{ show.d | join(', ') }})$ and the vertex is the arrow $w = {{ V }} - {{ X }} = ({{ show.w | join(', ') }})$, with $w \cdot d = {{ show.wd }}$ and $d \cdot d = {{ show.dd }}$. The projection of $w$ onto $d$ leads from ${{ X }}$ to the foot:

$$
F = {{ X }} + \frac{w \cdot d}{d \cdot d}\, d = {{ X }} {{ show.step_tex }} = \left({{ show.foot_tex | join(', ') }}\right)
$$

What the projection leaves of $w$ is the arrow from $F$ to ${{ V }}$, at a right angle to the side. Its length is the height, ${{ show.h_tex }}$.

{% if show.beyond -%}
The factor ${{ show.kappa_tex }}$ is not between $0$ and $1$, so the foot is not on the side itself: it lies on the line beyond ${{ show.beyond }}$, and the triangle has an obtuse angle at ${{ show.beyond }}$.
{%- else -%}
The factor ${{ show.kappa_tex }}$ is between $0$ and $1$, so the foot lies on the side itself, between ${{ X }}$ and ${{ Y }}$.
{%- endif %}

Two things go wrong here more than any other. The division is by $d \cdot d$, the squared length of $d$, not by its length. And the projection is an arrow that starts at ${{ X }}$: the foot is a point, and ${{ X }}$ has to be added to reach it.

If this checkpoint cost you more than it should, the practice problem for it is *Along the Line and Away from It*.

## Next

The same triangle, for the last time: which way it faces, and how large it is.

## What the result shows

{% set X = side[0] -%}
{% set Y = side[1] -%}
{% set V = height_from -%}
![Your triangle laid flat, with the side along the page. From ${{ X }}$: the side $d$ (blue) and the arrow $w$ to ${{ V }}$ (orange). The projection of $w$ onto $d$ (purple) ends at the foot $F$. The rest of $w$, from $F$ to ${{ V }}$ (green), is the height.](figure:height_projection)

Look at the triangle from ${{ X }}$. The side is the arrow $d = {{ Y }} - {{ X }} = ({{ show.d | join(', ') }})$, and the arrow to the vertex is $w = {{ V }} - {{ X }} = ({{ show.w | join(', ') }})$. Here $w \cdot d = {{ show.wd }}$ and $d \cdot d = {{ show.dd }}$. Project $w$ onto $d$, and you go from ${{ X }}$ to the foot:

$$
F = {{ X }} + \frac{w \cdot d}{d \cdot d}\, d = {{ X }} {{ show.step_tex }} = \left({{ show.foot_tex | join(', ') }}\right)
$$

What is left of $w$ is the arrow from $F$ to ${{ V }}$. It meets the line at a right angle, and its length is the height, ${{ show.h_tex }}$.

{% if show.beyond -%}
The number ${{ show.kappa_tex }}$ in front of $d$ is not between $0$ and $1$, so the foot is not on the side itself. It lies on the line, past ${{ show.beyond }}$, and the triangle has an obtuse angle at ${{ show.beyond }}$.
{%- else -%}
The number ${{ show.kappa_tex }}$ in front of $d$ is between $0$ and $1$, so the foot lies on the side itself, between ${{ X }}$ and ${{ Y }}$.
{%- endif %}

Two mistakes are common here. The first is to divide by the length of $d$: divide by $d \cdot d$, its squared length. The second is to stop at the arrow: the projection starts at ${{ X }}$, and the foot is a point, so add ${{ X }}$.

If this checkpoint was harder than it should be, the practice problem for it is *Along the Line and Away from It*.

## Next

The same triangle, one last time: which way it faces, and how large it is.

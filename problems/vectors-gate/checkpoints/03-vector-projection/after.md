{% set X = side[0] -%}
{% set Y = side[1] -%}
{% set V = height_from -%}
## The projection leads to the foot

![Your triangle laid flat on the page. The projection of $w$ (orange) onto $d$ (blue) is the purple arrow from ${{ X }}$ to the foot $F$. The rest of $w$ (green) is the height.](figure:height_projection)

Two arrows leave ${{ X }}$: $d = {{ Y }} - {{ X }} = ({{ show.d | join(', ') }})$ along the side, and $w = {{ V }} - {{ X }} = ({{ show.w | join(', ') }})$ to the vertex. Here ${w \cdot d} = {{ show.wd }}$ and ${d \cdot d} = {{ show.dd }}$. The projection of $w$ onto $d$ leads from ${{ X }}$ to the foot:

$$
F = {{ X }} + \frac{w \cdot d}{d \cdot d}\, d = {{ X }} {{ show.step_tex }} = \left({{ show.foot_tex | join(', ') }}\right)
$$

{% if show.beyond -%}
The number ${{ show.kappa_tex }}$ in front of $d$ is not between $0$ and $1$, so your foot lies past ${{ show.beyond }}$, outside the side.

{% endif -%}
What is left of $w$ is the arrow from $F$ to ${{ V }}$. It is at a right angle to the line, and its length is the height, ${{ show.h_tex }}$.

The slip here is to divide by the length of $d$, ${{ show.base_tex }}$, instead of by ${d \cdot d} = {{ show.dd }}$. The arrow still runs along the line, but it ends at the wrong point.

If this checkpoint was harder than it should be, the practice problem for it is *Along the Line and Away from It*.

## Next

The same triangle, one last time: which way it faces, and how large it is.

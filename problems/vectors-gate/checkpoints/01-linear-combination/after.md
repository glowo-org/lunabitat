## What the result shows

![The plane of your triangle, laid flat on the page, with the grid that the two edges draw. From $A$: ${{ s_tex }}$ times along $B - A$ (blue), then ${{ t_tex }}$ times along $C - A$ (orange), to $P$.](figure:combination_walk)

{% if mode == "forward" -%}
From $A$, you walked ${{ s_tex }}$ times{% if s[0] < 0 %} (backwards, since it is negative){% endif %} along the edge $B - A = ({{ show.e1 | join(', ') }})$ and ${{ t_tex }}$ times{% if t[0] < 0 %} (backwards, since it is negative){% endif %} along the edge $C - A = ({{ show.e2 | join(', ') }})$. You arrived at $P = ({{ P_tex | join(', ') }})$.

So the two numbers are an address of $P$ in the plane of the triangle. They say where $P$ is just as well as its three coordinates do.

Another attempt may ask the other way round: $P$ is given, and you find $s$ and $t$.
{%- else -%}
$s = {{ s_tex }}$ and $t = {{ t_tex }}$: from $A$, walk that many times along the edge $B - A = ({{ show.e1 | join(', ') }})$ and along the edge $C - A = ({{ show.e2 | join(', ') }})$, and you arrive at $P$.

Two of the three coordinate equations were enough to find the two numbers, and the third one agreed. That agreement is what "$P$ lies in the plane" means. For a point off the plane, no pair $s$, $t$ fits all three equations.

Another attempt may ask the other way round: $s$ and $t$ are given, and you find $P$.
{%- endif %}

Two mistakes are common here. The first mistake is to mix up the numbers: $s$ goes with $B - A$, and $t$ with $C - A$. The second is to start at the origin: the walk starts at $A$, so take $A$ away before you combine, and add it back after.

If this checkpoint was harder than it should be, the practice problem for it is *Mixing Two Colours*.

## Next

The same triangle, and one of its angles.

## An address in the plane

![The plane of your triangle, laid flat on the page, and the walk from $A$ to $P$: first along $B - A$ (blue), then along $C - A$ (orange).](figure:combination_walk)

Start at $A$. Go ${{ s_tex }}$ times along the edge $B - A = ({{ show.e1 | join(', ') }})$, then ${{ t_tex }}$ times along the edge $C - A = ({{ show.e2 | join(', ') }})$, and you arrive at $P = ({{ P_tex | join(', ') }})$.{% if s[0] < 0 or t[0] < 0 %} A negative number means that you go backwards.{% endif %}

So $s$ and $t$ are an address of $P$ in the plane of the triangle. They say where $P$ is just as well as its three coordinates do.

{% if mode == "forward" -%}
The slip here is to start at the origin. The two edges only say how to go on from $A$, so $A$ itself must be added too.
{%- else -%}
The slip here is to start at the origin. The walk along the edges goes from $A$ to $P$, so take $A$ away from $P$ before you look for $s$ and $t$.
{%- endif %}

If this checkpoint was harder than it should be, the practice problem for it is *Mixing Two Colours*.

## Next

The same triangle, and one of its angles.

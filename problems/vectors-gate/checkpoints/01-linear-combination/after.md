## What the result shows

{% if mode == "forward" -%}
From $A$ you took ${{ s_tex }}$ of the edge $B - A = ({{ show.e1 | join(', ') }})$ and ${{ t_tex }}$ of the edge $C - A = ({{ show.e2 | join(', ') }})$, and stood at $P = ({{ P_tex | join(', ') }})$. The two numbers are the address of $P$ in the plane of the triangle, as good as its three coordinates.

Another attempt may ask this the other way round: $P$ is given, and $s$ and $t$ are to be found.
{%- else -%}
$s = {{ s_tex }}$ and $t = {{ t_tex }}$: from $A$, that much of the edge $B - A = ({{ show.e1 | join(', ') }})$ and of the edge $C - A = ({{ show.e2 | join(', ') }})$ leads to $P$. Two of the three coordinate equations were enough to find the two numbers, and the third agreed. That agreement is what "$P$ lies in the plane" means: for a point off the plane, no $s$ and $t$ satisfy all three.

Another attempt may ask this the other way round: $s$ and $t$ are given, and $P$ is to be found.
{%- endif %}

Two things go wrong here more than any other. Each coefficient belongs to its own edge, $s$ to $B - A$ and $t$ to $C - A$. And the walk starts at $A$, not at the origin: the edges are differences of points, so $A$ is taken away before the combination and added back after it.

If this checkpoint cost you more than it should, the practice problem for it is *Mixing Two Colours*.

## Next

The same triangle, and one of its angles.

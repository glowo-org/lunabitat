## The length of the rest is the distance

Your rest is

$$
r = v - p = {{ rest | tex }}
$$

![Your $v$, its shadow $p$ and the rest $r$. From two other points of the line (hollow), the way to the tip of $v$ (dashed) is longer than $r$.{% if dim == 3 %} This is the flat plane that holds $v$ and $d$.{% endif %}{% if short_nearest %} $p$ is short here: $v$ is nearly at a right angle to $d$.{% endif %}](figure:nearest)

The length $\lVert r \rVert$ is how far the tip of $v$ is from the line. From any other point of the line, the way to the tip of $v$ is $r$ plus a step along the line. That step is at a right angle to $r$, so by Pythagoras it can only make the way longer.

## The foot, when the line misses the origin

{% if mode == "forward" -%}
Move everything by $-A$, and the line passes through the origin. Its direction is $e = B - A$, and the point becomes $w = Q - A$:

$$
e = {{ e | tex }}, \qquad w = {{ w | tex }}, \qquad \frac{w \cdot e}{e \cdot e} = {{ k_tex }}
$$

Now split $w$ along $e$. The shadow leads from $A$ to the foot $F$, and the rest leads from $F$ to $Q$:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e = ({{ foot_Q | join(', ') }}), \qquad \text{distance} = \lVert Q - F \rVert = {{ dist_tex }}
$$

![The shadow of $w = Q - A$ on the line (purple) leads from $A$ to the foot $F$. The length of the rest (green) is the distance.{% if dim == 3 %} This is the flat plane that holds the line and $Q$.{% endif %}{% if close_Q %} $Q$ is very near the line, so the right part shows $F$ and $Q$ close up.{% endif %}](figure:point_line)
{%- else -%}
Your foot $F$ was given, so $Q - F$ is already the rest. It is at a right angle to the direction $e = B - A$ of the line, and that gives the lost coordinate:

$$
e = {{ e | tex }}, \qquad (Q - F) \cdot e = 0 \quad\Longrightarrow\quad t = {{ t }}
$$

The distance is $\lVert Q - F \rVert = {{ dist_tex }}$.

![The line through $A$ and $B$, the foot $F$, and $Q$ with $t = {{ t }}$. The length of $Q - F$ (green) is the distance.{% if dim == 3 %} This is the flat plane that holds the line and $Q$.{% endif %}{% if close_Q %} $Q$ is very near the line, so the right part shows $F$ and $Q$ close up.{% endif %}](figure:point_line)

When the foot is not given, move everything by $-A$: the line passes through the origin, and the point becomes $w = Q - A$. The shadow of $w$ on $e$ then leads from $A$ to the foot:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e
$$
{%- endif %}

RANSAC calls this distance the **residual** of the point, and keeps the line with the most points whose residual is under a threshold.

## Next

One more thing comes out of the split: the mirror image of a point, on the other side of the line.

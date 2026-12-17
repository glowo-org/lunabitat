## The rest is a distance

Your rest is

$$
r = v - p = {{ rest | tex }}
$$

![Your $v$, its shadow $p$ and the rest $r$. The hollow points are two other points of the line: the way from each of them to the tip of $v$ (dashed) is longer than $r$.{% if dim == 3 %} This is the flat plane that holds $v$ and $d$.{% endif %}](figure:nearest)

$r$ is the part of $v$ away from the line along $d$, and its length means something. It is how far the tip of $v$ is from the line.

Look at the dashed segments. From any other point of the line, the way to the tip of $v$ is $r$ plus a step along the line. That step is at a right angle to $r$, so by Pythagoras it can only make the way longer. So the tip of $p$ is the nearest point of the line, and $\lVert r \rVert$ is the distance.

The same right angle splits the lengths too:

$$
\lVert v \rVert^2 = \lVert p \rVert^2 + \lVert r \rVert^2, \qquad \text{here} \quad {{ vv }} = {{ pp_tex }} + {{ rr_tex }}
$$

## A line that misses the origin

Move everything by $-A$, and the line passes through the origin again. Its direction is $e = B - A = {{ e | tex }}$, and the point becomes $w = Q - A$.

{% if mode == "forward" -%}
With your numbers, $w = {{ w | tex }}$, $w \cdot e = {{ we }}$ and $e \cdot e = {{ ee }}$. Now it is checkpoint 1 again. The shadow of $w$ on $e$ leads from $A$ to the foot $F$, and the rest leads from $F$ to $Q$:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e = ({{ foot_Q | join(', ') }}), \qquad \text{distance} = \Bigl\lVert\, w - \frac{w \cdot e}{e \cdot e}\, e \,\Bigr\rVert
$$

![The line through $A$ and $B$, and $Q$. The shadow of $w = Q - A$ on the line (purple) leads from $A$ to the foot $F$; the rest (green) leads from $F$ to $Q$, and its length is the distance.{% if dim == 3 %} This is the flat plane that holds the line and $Q$.{% endif %}{% if close_Q %} $Q$ is very near the line, so the right part shows $F$ and $Q$ close up.{% endif %}](figure:point_line)

When you only want the distance, Pythagoras saves the subtraction:

$$
\text{distance}^2 = \lVert w \rVert^2 - \frac{(w \cdot e)^2}{e \cdot e} = {{ ww }} - {{ along2_tex }} = {{ dist2_tex }}, \qquad \text{distance} = {{ dist_tex }}
$$

Another attempt may ask this the other way round: the foot is given, and a coordinate of $Q$ is not.
{%- else -%}
Your attempt asked the question the other way round. Since the foot was given, the split is already made: $Q - F$ is the rest, and the rest is at a right angle to the line. That gives one equation for the one lost coordinate:

$$
(Q - F) \cdot e = 0 \quad\Longrightarrow\quad t = {{ t }}, \qquad Q - F = {{ n | tex }}
$$

![The line through $A$ and $B$, the foot $F$, and $Q$ with $t = {{ t }}$. $Q - F$ (green) meets the line at a right angle, and its length is the distance.{% if dim == 3 %} This is the flat plane that holds the line and $Q$.{% endif %}{% if close_Q %} $Q$ is very near the line, so the right part shows $F$ and $Q$ close up.{% endif %}](figure:point_line)

The distance is the length of $Q - F$: its square is $\lVert Q - F \rVert^2 = {{ nn }}$, so the distance is ${{ dist_tex }}$. Nothing had to be projected.

When the foot is not given, projecting finds it. The shadow of $w$ on $e$ leads from $A$ to the foot:

$$
F = A + \frac{w \cdot e}{e \cdot e}\, e
$$

Here $w \cdot e = {{ we }}$ and $e \cdot e = {{ ee }}$, and they lead to the $F$ you were given.
{%- endif %}

<!-- page -->

## The inlier test

![A line fit with numbers of its own. The shaded band reaches as far as the threshold on each side of the line. Points inside it (filled) are inliers, the others (hollow) are outliers. Each dashed green segment is a residual.](figure:ransac_band)

The distance from a point to a line is called the **residual** of the point. RANSAC fits a line like this: it draws a line through two points picked at random, and counts the points whose residual is under a threshold. It does this many times and keeps the line with the most inliers. So a robust line fit is mostly this one computation.

In 2D it is often done from the other side, with the line's normal. A line $ax + by + c = 0$ with $a^2 + b^2 = 1$ has the unit normal $n = (a, b)$. The distance of $Q$ from it is the length of the shadow of $Q - A$ on $n$, for any point $A$ of the line:

$$
\lvert n \cdot Q + c \rvert = \lvert n \cdot (Q - A) \rvert
$$

![The same distance read two ways. Split $Q - A$ along the line, and the rest (green, from $F$ to $Q$) is the distance. Split it along the normal $n$, and the shadow (green, from $A$) is just as long.](figure:normal_view)

You can split along the line and keep the rest, or split along the normal and keep the shadow. It is the same split, seen from each side.

## Next

You now have both pieces, of the vector and of the point. One more thing comes out of the split: the mirror image of a point, on the other side of the line.

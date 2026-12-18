{%- set sh = own.show -%}
{%- set fwd = own.mode == "forward" -%}
## Your map on its own grid

Your basis as the columns of a matrix, and its inverse:

$$
P = {{ sh.P | tex }} \qquad P^{-1} = {{ sh.Pinv | tex }}
$$

{% if fwd -%}
The matrix of your map in the basis $(u, v)$ is

$$
D = P^{-1} A\,P = {{ sh.Pinv | tex }} {{ sh.AP | tex }} = {{ sh.D | tex }}
$$

where the second matrix is $AP$. Its columns are $Au = ({{ sh.Au | join(", ") }})$ and $Av = ({{ sh.Av | join(", ") }})$: the points where $u$ and $v$ land, in the usual coordinates. $P^{-1}$ then writes each of them in $(u, v)$ coordinates, and those are the columns of $D$:

$$
A u = {{ sh.lands[0] }} \qquad A v = {{ sh.lands[1] }}
$$
{%- else -%}
The two lines $u \mapsto \dots$, $v \mapsto \dots$ of the brief give the columns of the matrix of your map in the basis $(u, v)$:

$$
D = {{ sh.D | tex }}
$$

To apply the map to a point in the usual coordinates, convert the point onto the grid with $P^{-1}$, apply $D$, and convert back with $P$:

$$
A = P\,D\,P^{-1} = {{ sh.PD | tex }} {{ sh.Pinv | tex }} = {{ sh.A | tex }}
$$

where the first matrix is $PD$. Check it on the basis: $Au = ({{ sh.Au | join(", ") }})$, and that is ${{ sh.lands[0] }}$. In the same way $Av = ({{ sh.Av | join(", ") }})$ is ${{ sh.lands[1] }}$.
{%- endif %}

{% if own_same_cell -%}
![Your map on the grid of $u$ and $v$. It sends $u$ to $v$ and $v$ to $u$, so the cell lands on itself: the purple cell covers the dashed one, $Au$ lies on the faint $v$, and $Av$ on the faint $u$. The hollow point is $q$, and the full point is where it lands.](figure:own_before_after)
{%- else -%}
![Your map on the grid of $u$ and $v$. Dashed and faint: one cell of the grid, $u$ and $v$ before the map. Purple, blue and orange: where they land. The hollow point is $q$, and the full point is where it lands.](figure:own_before_after)
{%- endif %}

{% if sh.kind == "stretch" -%}
The four numbers of $A$ do not show it, but on its own grid your map is only a **stretch**: {% if sh.D[0][0] == 1 %}nothing changes along $u${% else %}everything along $u$ is multiplied by ${{ sh.D[0][0] }}${% endif %}, and {% if sh.D[1][1] == 1 %}nothing changes along $v${% else %}everything along $v$ is multiplied by ${{ sh.D[1][1] }}${% endif %}.{% if sh.D[0][0] < 0 or sh.D[1][1] < 0 %} A negative factor puts the cell on the other side of the origin in that direction.{% endif %}
{%- elif sh.kind == "shear" -%}
On its own grid your map is a **shear**: {% if sh.D[0][1] != 0 %}$u$ stays where it is, and $v$ slides along the direction of $u${% else %}$v$ stays where it is, and $u$ slides along the direction of $v${% endif %}. Every point slides along one family of grid lines, and it slides further the further it is from the grid line through the origin.
{%- else -%}
On its own grid your map makes the two directions **change places**: $u$ lands on a multiple of $v$, and $v$ lands on a multiple of $u$. The lines of one family become the lines of the other.
{%- endif %}

## The point

The point $q$ is ${{ sh.x_recipe }}$ on the grid, and $({{ sh.x | join(", ") }})$ in the usual coordinates. On the grid the map is $D$:

$$
D {{ sh.c | tex }} = {{ sh.Dc | tex }}
$$

So $q$ lands on ${{ sh.land_recipe }}$. In the usual coordinates that is the point $Aq = ({{ sh.land | join(", ") }})$. {% if fwd %}The task asked for the first of these two answers, the coordinates $({{ sh.Dc | join(", ") }})$ on the grid. $({{ sh.land | join(", ") }})$ is the same point, written in the usual coordinates.{% else %}The task asked for the second of these two answers. $({{ sh.Dc | join(", ") }})$ is the same point, written on the grid.{% endif %}

## One equation behind both formulas

Multiply $D = P^{-1} A P$ by $P$ from the left:

$$
A\,P = P\,D = {{ sh.AP | tex }}
$$

Both sides say where $u$ and $v$ land, in the usual coordinates. On the left $A$ is applied to $u$ and to $v$. On the right the columns of $D$ are used as recipes on $u$ and $v$. Solve this one equation for $D$ and you get $P^{-1} A P$. Solve it for $A$ and you get $P D P^{-1}$.

With $P$ and $P^{-1}$ in each other's places you get another matrix:

$$
{% if fwd %}P\,A\,P^{-1}{% else %}P^{-1} D\,P{% endif %} = {{ sh.other_way | tex }}
$$

The test of the note shows that it is wrong: {% if fwd %}its columns do not say where $u$ and $v$ land{% else %}it does not send $u$ and $v$ to the two points of the brief{% endif %}.

## Why look for such a basis

A matrix is easy to use when it is simple. In the opening picture the matrix in the basis $(u, v)$ was diagonal: the map only stretches along $u$ and along $v$. Applying such a map five times is no harder than applying it once, because each coordinate is just multiplied five times by its own factor. Directions that a map only stretches are called **eigenvectors**. A later block of this track shows how to find them, and which maps have none.

Until then the basis is given to you, as it was here, or the problem itself suggests it: grey and two colour directions for a pixel, the axes of a camera for a motion.

## What to practise next

- Another attempt of this problem gives you other conventions in checkpoint 3 and another kind of map in checkpoint 4, perhaps in the other direction.
- If the inverses were the slow part, go back to *Undoing a Warp*. If the order of the factors was, go back to *Order of Composition*.
- The next problems of this block are about the bases whose inverse needs no work: unit vectors at right angles, such as the axes of a camera.

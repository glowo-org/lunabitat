{%- set sh = own.show -%}
{%- set fwd = own.mode == "forward" -%}
## One equation, two formulas

Write $u$ and $v$ as the columns of $P$. Then where they land can be said in two ways, both in the usual coordinates:

$$
A\,P = P\,D = {{ sh.AP | tex }}
$$

On the left, $A$ is applied to $u$ and to $v$. On the right, the columns of $D$ are recipes, and $P$ follows them: $Au = {{ sh.lands[0] }}$ and $Av = {{ sh.lands[1] }}$.

{% if fwd -%}
You knew $A$ and wanted $D$. Multiply by $P^{-1}$ from the left:

$$
D = P^{-1} A\,P = {{ sh.Pinv | tex }} {{ sh.AP | tex }} = {{ sh.D | tex }}
$$

If you know $D$ and want $A$, multiply by $P^{-1}$ from the right: that is the $A = P D P^{-1}$ of checkpoint 2.
{%- else -%}
You knew $D$, from the two lines of the brief, and wanted $A$. Multiply by $P^{-1}$ from the right:

$$
D = {{ sh.D | tex }} \qquad A = P\,D\,P^{-1} = {{ sh.PD | tex }} {{ sh.Pinv | tex }} = {{ sh.A | tex }}
$$

If you know $A$ and want $D$, multiply by $P^{-1}$ from the left: $D = P^{-1} A P$.
{%- endif %} When you are not sure which formula you need, start from $AP = PD$.

## Your map on its own grid

{% if own_same_cell -%}
![Your map sends $u$ to $v$ and $v$ to $u$, so the cell lands on itself: the purple cell covers the dashed one, $Au$ lies on the faint $v$, and $Av$ on the faint $u$. The hollow point is $q$, and the full point is where it lands.](figure:own_before_after)
{%- else -%}
![Dashed and faint: one cell of the grid, $u$ and $v$ before the map. Purple, blue and orange: where they land. The hollow point is $q$, and the full point is where it lands.](figure:own_before_after)
{%- endif %}

{% if sh.kind == "stretch" -%}
The four numbers of $A$ do not show it, but your map is only a **stretch**: {% if sh.D[0][0] == 1 %}nothing changes along $u${% else %}everything along $u$ is multiplied by ${{ sh.D[0][0] }}${% endif %}, and {% if sh.D[1][1] == 1 %}nothing changes along $v${% else %}everything along $v$ is multiplied by ${{ sh.D[1][1] }}${% endif %}.
{%- elif sh.kind == "shear" -%}
The four numbers of $A$ do not show it, but your map is a **shear**: {% if sh.D[0][1] != 0 %}$u$ stays where it is, and $v$ slides along the direction of $u${% else %}$v$ stays where it is, and $u$ slides along the direction of $v${% endif %}.
{%- else -%}
The four numbers of $A$ do not show it, but your map makes the two directions **change places**: $u$ lands on a multiple of $v$, and $v$ lands on a multiple of $u$.
{%- endif %}

The point $q = {{ sh.x_recipe }}$ is easy to follow there:

$$
D {{ sh.c | tex }} = {{ sh.Dc | tex }}
$$

{% if fwd -%}
These are the coordinates you were asked for. In the usual coordinates the same point is ${{ sh.land_recipe }} = ({{ sh.land | join(", ") }})$, which is $Aq$.
{%- else -%}
These are the coordinates on the grid. You were asked for the same point in the usual coordinates: ${{ sh.land_recipe }} = ({{ sh.land | join(", ") }})$, which is $Aq$.
{%- endif %}

## Where such a basis comes from

Sometimes the problem suggests it: grey and two colour directions for a pixel, the axes of a camera for a motion. Here it was given to you. In the opening picture, the map only stretches along $u$ and along $v$. Such directions are called **eigenvectors**, and a later block of this track shows how to find them from the matrix.

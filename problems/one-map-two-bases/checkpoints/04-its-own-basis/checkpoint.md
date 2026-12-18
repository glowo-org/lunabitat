---
title: A map in its own basis
kind: answer
fields: [M, w]
label_M: "{% if own.mode == 'forward' %}The matrix $D$ of the map in the basis $u = ({{ own.u | join(', ') }})$, $v = ({{ own.v | join(', ') }})$, for the map with the usual matrix $A = {{ own.A | tex }}${% else %}The usual matrix $A$ of the map that sends $u = ({{ own.u | join(', ') }})$ to ${{ own.lands[0] }}$ and $v = ({{ own.v | join(', ') }})$ to ${{ own.lands[1] }}${% endif %}: entry by entry as you would write it on paper"
label_w: "{% if own.mode == 'forward' %}The $(u, v)$ coordinates of the point where $q = ({{ own.x | join(', ') }})$ lands: the coordinate along $u$ in the top box, the one along $v$ in the bottom box{% else %}The point where $q = {{ own.show.x_recipe }}$ lands, in the usual coordinates: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box{% endif %}"
---
## The columns of a matrix, in any basis

*Where the Basis Lands* gave you one sentence for reading a matrix: its columns are the places where $e_1$ and $e_2$ land. That sentence works in every basis.

Take a basis $u$, $v$ of the plane. The **matrix of a map in the basis $(u, v)$** has two columns: where $u$ lands and where $v$ lands, both written in $(u, v)$ coordinates. This matrix takes the $(u, v)$ coordinates of a point and gives the $(u, v)$ coordinates of the point where it lands.

Look again at the map of the opening picture:

![The map of the opening picture, on squared paper and on paper ruled along $u = (1, 1)$ and $v = (-2, 1)$.](figure:two_grids)

On squared paper its matrix is $A$. Apply $A$ to the two basis vectors:

$$
A = \begin{bmatrix} 3 & -2 \\ -1 & 2 \end{bmatrix} \qquad A u = \begin{bmatrix} 1 \\ 1 \end{bmatrix} = u \qquad A v = \begin{bmatrix} -8 \\ 4 \end{bmatrix} = 4\,v
$$

So $u$ lands on $1\,u + 0\,v$, and $v$ lands on $0\,u + 4\,v$. These coordinates are the columns of the matrix of the map in the basis $(u, v)$:

$$
D = \begin{bmatrix} 1 & 0 \\ 0 & 4 \end{bmatrix}
$$

The route of the last two checkpoints gives the same matrix. Write $u$ and $v$ as the columns of $P$. To apply the map to $(u, v)$ coordinates, convert them into the usual coordinates with $P$, apply $A$, and convert back with $P^{-1}$:

$$
D = P^{-1} A\,P
$$

{% if own.mode == "forward" -%}
## Your map

A map of the plane has, on squared paper, the matrix

$$
A = {{ own.A | tex }}
$$

Somebody tells you that it is easier to understand in the basis

$$
u = {{ own.u | tex }} \qquad v = {{ own.v | tex }}
$$

![Your basis $u$, $v$ and one cell of the grid that it draws, shaded. The cell and the point $q$ are shown before the map: where they land is not drawn.](figure:your_basis)

## Task

1. Write the matrix $D$ of your map in the basis $(u, v)$.
2. The point $q = ({{ own.x | join(", ") }})$ is given in the usual coordinates. Find the $(u, v)$ coordinates of the point where the map sends it.

## What to submit

- $D$, entry by entry as you would write it on paper: two rows of two boxes.
- The landing point of $q$ in $(u, v)$ coordinates: its coordinate along $u$ in the top box, its coordinate along $v$ in the bottom box.

## Note

You can test your $D$ with one product. Its first column says where $u$ lands, as a combination of $u$ and $v$. Compute $Au$ and compare.
{%- else -%}
## Your map

A map of the plane is described on a grid of its own. The grid is drawn by the basis

$$
u = {{ own.u | tex }} \qquad v = {{ own.v | tex }}
$$

and the map sends

$$
u \ \longmapsto\ {{ own.lands[0] }} \qquad\qquad v \ \longmapsto\ {{ own.lands[1] }}
$$

![Your basis and the grid that it draws, with one cell shaded. The cell and the point $q$ are shown before the map: where they land is not drawn.](figure:your_basis)

A program cannot use the map in this form. It keeps its points in the usual coordinates, so it needs the usual matrix: the matrix $A$ for which $Ax$ is the landing point of $x$, with both written in the usual coordinates.

## Task

1. Write the usual matrix $A$ of your map.
2. The point $q$ is given on the grid: $q = {{ own.show.x_recipe }}$, so its $(u, v)$ coordinates are $({{ own.c | join(", ") }})$. Find the point where the map sends it, in the usual coordinates.

## What to submit

- $A$, entry by entry as you would write it on paper: two rows of two boxes.
- The landing point of $q$ in the usual coordinates: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

## Note

Start with the matrix of the map in the basis $(u, v)$. You can read it from the two lines $u \mapsto \dots$ and $v \mapsto \dots$: their coefficients are its columns. And you can test your $A$ with one product: $Au$ must be the point where $u$ lands.
{%- endif %}

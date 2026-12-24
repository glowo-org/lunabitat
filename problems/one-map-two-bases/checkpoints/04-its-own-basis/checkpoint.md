---
title: A map in its own basis
kind: answer
fields: [M, w]
label_M: "{% if own.mode == 'forward' %}The matrix $D$ of the map in the basis $u = ({{ own.u | join(', ') }})$, $v = ({{ own.v | join(', ') }})$, for the map with the usual matrix $A = {{ own.A | tex }}${% else %}The usual matrix $A$ of the map that sends $u = ({{ own.u | join(', ') }})$ to ${{ own.lands[0] }}$ and $v = ({{ own.v | join(', ') }})$ to ${{ own.lands[1] }}${% endif %}: entry by entry as you would write it on paper"
label_w: "{% if own.mode == 'forward' %}The $(u, v)$ coordinates of the point where $q = ({{ own.x | join(', ') }})$ lands: the coordinate along $u$ in the top box, the one along $v$ in the bottom box{% else %}The point where $q = {{ own.show.x_recipe }}$ lands, in the usual coordinates: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box{% endif %}"
---
The columns of a matrix are the places where $e_1$ and $e_2$ land (*Where the Basis Lands*). That works in every basis.

Take a basis $u$, $v$ of the plane. The **matrix of a map in the basis $(u, v)$** has two columns: where $u$ lands and where $v$ lands, both written in $(u, v)$ coordinates. This matrix takes the $(u, v)$ coordinates of a point and gives the $(u, v)$ coordinates of the point where it lands.

In the opening picture, $u$ lands on $1\,u + 0\,v$ and $v$ lands on $0\,u + 4\,v$. So the columns there are $(1, 0)$ and $(0, 4)$.

{% if own.mode == "forward" -%}
## Your map

A map of the plane has, on squared paper, the matrix

$$
A = {{ own.A | tex }}
$$

It is easier to understand in the basis

$$
u = {{ own.u | tex }} \qquad v = {{ own.v | tex }}
$$

![Your basis $u$, $v$ and one cell of the grid that it draws, shaded. The cell and the point $q$ are shown before the map.](figure:your_basis)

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

![Your basis and the grid that it draws, with one cell shaded. The cell and the point $q$ are shown before the map.](figure:your_basis)

A program keeps its points in the usual coordinates. So it needs the usual matrix: the matrix $A$ for which $Ax$ is the landing point of $x$, with both written in the usual coordinates.

## Task

1. Write the usual matrix $A$ of your map.
2. The point $q$ is given on the grid: $q = {{ own.show.x_recipe }}$, so its $(u, v)$ coordinates are $({{ own.c | join(", ") }})$. Find the point where the map sends it, in the usual coordinates.

## What to submit

- $A$, entry by entry as you would write it on paper: two rows of two boxes.
- The landing point of $q$ in the usual coordinates: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

## Note

Start with the matrix of the map in the basis $(u, v)$: its columns say where $u$ and $v$ land. And you can test your $A$ with one product: $Au$ must be the point where $u$ lands.
{%- endif %}

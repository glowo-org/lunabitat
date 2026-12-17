---
title: Two motions in a row
kind: answer
fields: [R, t]
label_R: "The rotation block $R$, three rows and three columns, of the single rigid motion $M$ that {% if chain.stated3 == 'words' %}moves a point first by ${{ chain.first3 }}$, then by ${{ chain.last3 }}${% else %}does the work of the two lines `Y = {{ chain.first3 }} @ X` and `Z = {{ chain.last3 }} @ Y`, so that `Z = M @ X`{% endif %}, for $A = {{ chain.A | tex }}$ and $B = {{ chain.B | tex }}$: entry by entry as you would write it on paper"
label_t: "The translation $t$ of the same $M$: its three entries from top to bottom"
---
## Rigid motions

Checkpoint 2 ended on a matrix made of a rotation block $R$ and a column $t$. It turns, then it shifts: a point $q$ goes to $Rq + t$. Nothing is stretched and nothing is bent, so this kind of map is called a **rigid motion**. Vision uses rigid motions to say where a camera or an object is, and those live in space.

In space, the idea is the same; only the sizes of the matrices change. You write a point $X = (x, y, z)$ as $(x, y, z, 1)$. The rotation $R$ has three rows and three columns, the translation $t$ has three entries, and the matrix of the motion has four rows and four columns:

$$
\begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix} \begin{bmatrix} X \\ 1 \end{bmatrix} = \begin{bmatrix} RX + t \\ 1 \end{bmatrix}
$$

This matrix is written in **blocks**: $R$ stands for nine entries, $t$ and $X$ for three each, and the 0 for a row of three zeros. For example, if $R$ is the identity and $t = (1, 2, 3)$, the motion only shifts: the point $(4, 0, 0)$ goes to $(5, 2, 3)$.

## Your motions

$$
A = {{ chain.A | tex }} \qquad B = {{ chain.B | tex }}
$$

Call their blocks $R_A$, $t_A$ and $R_B$, $t_B$. Each rotation block sends every axis onto an axis, forwards or backwards: each of its columns is a basis vector or the negative of one.

![What each motion does to a card with an F on it (dashed: where it starts). It turns the card about the origin, then shifts it by its translation.](figure:two_motions)

{% if chain.stated3 == "words" -%}
A point is moved **first by ${{ chain.first3 }}$**. The result is **then moved by ${{ chain.last3 }}$**.
{%- else -%}
A program moves a point in two lines. `X` is the point as a vector of four entries that ends with a 1:

```python
Y = {{ chain.first3 }} @ X
Z = {{ chain.last3 }} @ Y
```

`@` is numpy's product of a matrix with a vector, and of two matrices.
{%- endif %}

## Task

{% if chain.stated3 == "words" -%}
Find the single matrix $M$ that does both moves at once: $M$ times $(x, y, z, 1)$ is where the point $(x, y, z)$ is at the end, with a 1 below it.
{%- else -%}
The program has a million points to move, so it should multiply the two matrices once and apply the result to every point. Find the single matrix $M$ for which `M @ X` gives the `Z` of the second line, for every point.
{%- endif %} $M$ is a rigid motion again, so it has the form

$$
M = \begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix}
$$

Give its two blocks.

## What to submit

- $R$, the rotation block of $M$: three rows of three boxes, entry by entry as you would write it on paper.
- $t$, the translation of $M$: its three entries from top to bottom.

## Note

Once you know which product $M$ is, you can multiply the two matrices entry by entry: sixteen dot products. The blocks make it shorter. Look at what the last rows, $(0, 0, 0, 1)$ in both matrices, do to the product.

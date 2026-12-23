---
title: Two motions in a row
kind: answer
fields: [R, t]
label_R: "The rotation block $R$, three rows and three columns, of the single rigid motion $M$ that {% if chain.stated3 == 'words' %}moves a point first by ${{ chain.first3 }}$, then by ${{ chain.last3 }}${% else %}does the work of the two lines `Y = {{ chain.first3 }} @ X` and `Z = {{ chain.last3 }} @ Y`, so that `Z = M @ X`{% endif %}, for $A = {{ chain.A | tex }}$ and $B = {{ chain.B | tex }}$: entry by entry as you would write it on paper"
label_t: "The translation $t$ of the same $M$: its three entries from top to bottom"
---
The matrix of checkpoint 2 turns, then shifts: a point $q$ goes to $Rq + t$, where $R$ is its rotation block and $t$ its last column. Such a map is called a **[rigid motion](concept:rigid-transform)**, and vision uses it to say where a camera or an object is in space. Two of them in a row make one again, and here you find it.

In space, a point $X = (x, y, z)$ is written as $(x, y, z, 1)$, and the matrix of the motion has four rows and four columns. In blocks, $R$ stands for nine entries, $t$ and $X$ for three each, and the 0 for a row of three zeros:

$$
\begin{bmatrix} R & t \\ 0 & 1 \end{bmatrix} \begin{bmatrix} X \\ 1 \end{bmatrix} = \begin{bmatrix} RX + t \\ 1 \end{bmatrix}
$$

## Your motions

$$
A = {{ chain.A | tex }} \qquad B = {{ chain.B | tex }}
$$

Call their blocks $R_A$, $t_A$ and $R_B$, $t_B$.

![What each motion does to a card with an F on it (dashed: where it starts). It turns the card about the origin, then shifts it by its translation.](figure:two_motions)

{% if chain.stated3 == "words" -%}
A point is moved **first by ${{ chain.first3 }}$**. The result is **then moved by ${{ chain.last3 }}$**.
{%- else -%}
A program moves a point in two lines. `X` is the point as a vector of four entries that ends with a 1, and `@` is numpy's matrix product:

```python
Y = {{ chain.first3 }} @ X
Z = {{ chain.last3 }} @ Y
```
{%- endif %}

## Task

{% if chain.stated3 == "words" -%}
Find the single matrix $M$ that does both moves at once: $M$ times $(x, y, z, 1)$ is where the point $(x, y, z)$ is at the end, with a 1 below it.
{%- else -%}
The program has a million points to move, so it should multiply the two matrices once. Find the single matrix $M$ for which `M @ X` gives the `Z` of the second line, for every point.
{%- endif %} $M$ is a rigid motion again: give its two blocks.

## What to submit

- $R$, the rotation block of $M$: three rows of three boxes, entry by entry as you would write it on paper.
- $t$, the translation of $M$: its three entries from top to bottom.

<!-- hints -->
Sixteen dot products work, but you can do less. In blocks, each matrix sends a point $X$ to $RX + t$, and its last row $(0, 0, 0, 1)$ only keeps the 1. Where is $X$ after both motions?

<!-- hint -->
Put the whole result of the motion that acts first into the other one, in the place of $X$. Then sort the terms: what multiplies $X$ is your block $R$, and the rest is $t$.
<!-- /hints -->

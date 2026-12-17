---
title: One point, step by step
kind: answer
fields: [mid, end]
label_mid: "Where the point $X = ({{ chain.X | join(', ') }})$ is after the first of the two motions has acted on it and before the other one has, when {% if chain.stated4 == 'code' %}a program computes `M = {{ chain.last4 }} @ {{ chain.first4 }}` and then `M @ X`{% else %}it is sent to $MX$ with $M = {{ chain.last4 }}{{ chain.first4 }}${% endif %}, for $A = {{ chain.A | tex }}$ and $B = {{ chain.B | tex }}$: its $x$, $y$, $z$ from top to bottom, without the 1"
label_end: "Where the same point is after both motions: its $x$, $y$, $z$ from top to bottom, without the 1"
---
Here are the two motions of checkpoint 3 once more, and a point of space for them to move:

$$
A = {{ chain.A | tex }} \qquad B = {{ chain.B | tex }} \qquad X = {{ chain.X | tex }}
$$

![What $A$ and $B$ each do to the card, as in checkpoint 3 (dashed: where it starts).](figure:two_motions)

![The point $X$, with guides down to the floor and across to the axes.](figure:point_X)

{% if chain.stated4 == "code" -%}
This time a program multiplies the two matrices first, then applies the product to the point. `X` is the point as a vector of four entries that ends with a 1:

```python
M = {{ chain.last4 }} @ {{ chain.first4 }}
Y = M @ X
```

`@` is numpy's product of two matrices, and of a matrix with a vector.
{%- else -%}
This time the two matrices are multiplied first, and the product is applied to the point:

$$
Y = M X \qquad \text{with} \quad M = {{ chain.last4 }}{{ chain.first4 }}
$$

Here $X$ and $Y$ carry a 1 as their fourth entry.
{%- endif %}

Here the point is never stored between the two motions. Still, they act on it one after the other, and the product tells you which one acts first.

## Task

1. Where is the point after the first of the two motions has acted on it, and before the other one has?
2. Where is it after both? That is {% if chain.stated4 == "code" %}what `Y` holds{% else %}$Y${% endif %}, without its 1.

## What to submit

Two points of space: the place after the first motion alone, and the place after both. Give each with its $x$, $y$ and $z$ from top to bottom. Do not type the 1 of the homogeneous coordinates.

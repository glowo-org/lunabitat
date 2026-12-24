---
title: Finding the coefficients
kind: answer
fields: [a, b]
label_a: "The coefficient $a$ of $u$ in $a\,u + b\,v = w$, for $u = {{ u | tex }}$, $v = {{ v | tex }}$ and $w = {{ w | tex }}$"
label_b: "The coefficient $b$ of $v$ in the same equation"
---
Now the other way round: you get the end point $w$ of a walk, and you look for the coefficients.

Picture all the walks along $u$ and $v$ at once. They draw a slanted grid, with lines along $u$ and lines along $v$. The point $w$ sits on this grid, and its coefficients say where.

![An example: $u = (2, 1)$, $v = (1, -3)$ and $w = (9, 8)$. On the slanted grid, $w$ is 5 steps along $u$ and 1 step backwards along $v$.](figure:example_grid)

## Task

The same two arrows as before, and a point $w$:

$$
u = {{ u | tex }} \qquad v = {{ v | tex }} \qquad w = {{ w | tex }}
$$

![Your $u$ and $v$, and the point $w$.](figure:your_target)

Find the numbers $a$ and $b$ with

$$
a\,u + b\,v = w
$$

## What to submit

$a$, the coefficient of $u$, and $b$, the coefficient of $v$.

## Note

Two vectors are equal when their entries are equal. So the vector equation is two ordinary equations, one for the $x$ entries and one for the $y$ entries.

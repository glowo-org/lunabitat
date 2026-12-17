---
title: Finding the coefficients
kind: answer
fields: [a, b]
label_a: "The coefficient $a$ of $u$ in $a\,u + b\,v = w$, for $u = {{ u | tex }}$, $v = {{ v | tex }}$ and $w = {{ w | tex }}$"
label_b: "The coefficient $b$ of $v$ in the same equation"
---
The same two arrows as before. This time you get the end point $w$, and you look for the coefficients:

$$
u = {{ u | tex }} \qquad v = {{ v | tex }} \qquad w = {{ w | tex }}
$$

![Your $u$ and $v$, and the point $w$.](figure:your_target)

## Task

Find the numbers $a$ and $b$ with

$$
a\,u + b\,v = w
$$

## What to submit

$a$, the coefficient of $u$, and $b$, the coefficient of $v$.

## How to get there

Picture all the walks along $u$ and $v$ at once. They draw a slanted grid, with lines along $u$ and lines along $v$. The point $w$ sits on this grid, and its coefficients say where: so many steps along $u$, so many along $v$.

![The example below: $u = (2, 1)$, $v = (1, -3)$ and $w = (9, 8)$. On the slanted grid, $w$ is 5 steps along $u$ and 1 step backwards along $v$.](figure:example_grid)

To find the coefficients with numbers, use one fact: two vectors are equal when their entries are equal. So the vector equation is two ordinary equations, one for the $x$ entries and one for the $y$ entries:

$$
a\,u_x + b\,v_x = w_x \qquad a\,u_y + b\,v_y = w_y
$$

Put in your numbers and solve the two equations as usual. Multiply each equation by a number so that $a$ gets the same factor in both. Subtract one equation from the other: $a$ is gone, and only $b$ is left.

Then check: compute $a\,u + b\,v$ as in checkpoint 1. If you do not get $w$, something went wrong on the way.

## Example

With $u = (2, 1)$, $v = (1, -3)$ and $w = (9, 8)$, the two equations are

$$
2a + b = 9 \qquad a - 3b = 8
$$

The second one says $a = 8 + 3b$. Put that into the first one: $16 + 7b = 9$, so $b = -1$ and $a = 5$. Check: $5u - v = (10, 5) - (1, -3) = (9, 8)$.

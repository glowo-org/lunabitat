---
title: "Matrix times vector: the first step"
kind: answer
skills: [matrix-vector]
fields: [A, q]
label_A: "The matrix $A$ of the linear map that sends $({{ u1 | join(', ') }})$ to $({{ w1 | join(', ') }})$ and $({{ u2 | join(', ') }})$ to $({{ w2 | join(', ') }})$, entry by entry as you would write it on paper"
label_q: "The point where that map sends the corner $Q = ({{ corner | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
An augmentation pipeline warps every training patch before the network sees it. This one has two steps, and each step is a linear map of the plane. The origin is at the centre of the patch, and $y$ points down, as on a screen. The four corners of the patch are

$$
({{ table[0] | join(', ') }}) \qquad ({{ table[1] | join(', ') }}) \qquad ({{ table[2] | join(', ') }}) \qquad ({{ table[3] | join(', ') }})
$$

A point is a column, and the matrix of a map stands to the left of the point it moves: the step with the matrix $A$ sends the point $x$ to $Ax$.

## The first step

You do not get the matrix of the first step, $A$. You only know where it sends two points:

- the point $({{ u1 | join(', ') }})$ goes to $({{ w1 | join(', ') }})$;
- the point $({{ u2 | join(', ') }})$ goes to $({{ w2 | join(', ') }})$.

![Left: the two points. Right: where the step $A$ sends them, each in its colour.](figure:given_points)

## What to submit

- The matrix $A$ of this step, entry by entry as you would write it on paper: the form shows two rows of two boxes.
- The point where $A$ sends the corner $Q = ({{ corner | join(', ') }})$ of the patch: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

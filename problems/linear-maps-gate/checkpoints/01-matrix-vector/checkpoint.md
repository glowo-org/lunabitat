---
title: "Matrix times vector: the first step"
kind: answer
fields: [A, q]
label_A: "The matrix $A$ of the linear map that sends $({{ u1 | join(', ') }})$ to $({{ w1 | join(', ') }})$ and $({{ u2 | join(', ') }})$ to $({{ w2 | join(', ') }})$, entry by entry as you would write it on paper"
label_q: "The point where that map sends the corner $Q = ({{ corner | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
An augmentation pipeline warps every training patch before the network sees it. This one has two steps, each a linear map of the plane. The origin is at the centre of the patch, and the patch has its four corners at

$$
({{ table[0] | join(', ') }}) \qquad ({{ table[1] | join(', ') }}) \qquad ({{ table[2] | join(', ') }}) \qquad ({{ table[3] | join(', ') }})
$$

A point is written as a column, and the matrix of a map stands to the left of the point it moves: the step with the matrix $A$ sends the point $x$ to $Ax$.

## The first step

The first step, $A$, came without its matrix. All that is on record is where it sends two points:

- the point $({{ u1 | join(', ') }})$ goes to $({{ w1 | join(', ') }})$;
- the point $({{ u2 | join(', ') }})$ goes to $({{ w2 | join(', ') }})$.

## What to submit

- The matrix $A$ of this step, entry by entry as you would write it on paper: the form shows two rows of two boxes.
- The point where $A$ sends the corner $Q = ({{ corner | join(', ') }})$ of the patch: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

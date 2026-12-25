---
title: "Matrix times vector: the first step"
kind: answer
skills: [matrix-vector-product]
fields: [A, q]
label_A: "The matrix $A$ of the linear map that sends $({{ u1 | join(', ') }})$ to $({{ w1 | join(', ') }})$ and $({{ u2 | join(', ') }})$ to $({{ w2 | join(', ') }})$, entry by entry as you would write it on paper"
label_q: "The point where that map sends the corner $Q = ({{ corner | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
The first step of the pipeline is a linear map of the plane with a matrix $A$: it sends the point $x$, written as a column, to $Ax$.

You do not get $A$. You only know where it sends two points:

- the point $({{ u1 | join(', ') }})$ goes to $({{ w1 | join(', ') }})$;
- the point $({{ u2 | join(', ') }})$ goes to $({{ w2 | join(', ') }})$.

![Your screen, with $y$ down. Left: the two points. Right: where the step $A$ sends them, each in its colour.](figure:given_points)

## What to submit

- The matrix $A$, entry by entry as you would write it on paper.
- The point where $A$ sends the corner $Q = ({{ corner | join(', ') }})$ of the patch: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

---
title: "Cross product: a normal and an area"
kind: answer
skills: [cross-product]
fields: [n, area]
label_n: "The unit normal $n$ of the triangle with $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$ that points to the side of the camera at $E = ({{ E | join(', ') }})$: its $x$, $y$, $z$ entries from top to bottom"
label_area: "The area of the triangle $ABC$"
---
The same triangle, and a camera at the point $E$:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }}) \qquad E = ({{ E | join(', ') }})
$$

![Your triangle and the camera $E$ (teal).](figure:normal_givens)

Two arrows of length 1 stand at a right angle to the plane of the triangle, one on each side of it. The camera is not in that plane, so exactly one of the two arrows points to the camera's side. That arrow is the **normal** $n$ of this checkpoint.

## What to submit

- $n$: of length 1, at a right angle to the plane of the triangle, pointing to the side of the plane where the camera is. Its $x$, $y$ and $z$ entries go from top to bottom.
- The area of the triangle.

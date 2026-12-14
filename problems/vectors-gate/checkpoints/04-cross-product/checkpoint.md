---
title: "Cross product: a normal and an area"
kind: answer
fields: [n, area]
label_n: "The unit normal $n$ of the triangle with $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$ that points to the side of the camera at $E = ({{ E | join(', ') }})$: its $x$, $y$, $z$ entries from top to bottom"
label_area: "The area of the triangle $ABC$"
---
The same triangle, and a camera at the point $E$:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }}) \qquad E = ({{ E | join(', ') }})
$$

Two vectors of length 1 are perpendicular to the plane of the triangle, each the opposite of the other. The camera is not in that plane, so one of the two points to the camera's side of it. That one is the **normal** $n$ of this checkpoint.

## What to submit

- $n$: of length 1, perpendicular to the plane of the triangle, pointing to the side of the plane on which the camera is. Its $x$, $y$ and $z$ entries go from top to bottom.
- The area of the triangle.

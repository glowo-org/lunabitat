---
title: "Dot product: an angle"
kind: answer
skills: [dot-product]
fields: [angle]
label_angle: "The angle of the triangle at the vertex ${{ angle_at }}$, in degrees, for $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$"
---
The same triangle:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

![The green arc marks the angle at ${{ angle_at }}$. Do not measure it: a drawing of space changes the size of angles.](figure:angle_givens)

## What to submit

The angle at the vertex ${{ angle_at }}$, inside the triangle, **in degrees**: a number between $0$ and $180$. It is not a round number.

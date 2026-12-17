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

![The green arc marks the angle at ${{ angle_at }}$. A drawing of space changes the size of angles, so do not measure it: compute it.](figure:angle_givens)

## What to submit

The angle of the triangle at the vertex ${{ angle_at }}$: the angle between the two sides that meet at ${{ angle_at }}$, inside the triangle. Give it **in degrees**, as a number between $0$ and $180$.

It is not a round number.

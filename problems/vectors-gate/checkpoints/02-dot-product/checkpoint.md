---
title: "Dot product: an angle"
kind: answer
fields: [angle]
label_angle: "The angle of the triangle at the vertex ${{ angle_at }}$, in degrees, for $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ and $C = ({{ C | join(', ') }})$"
---
The same triangle:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

## What to submit

The angle of the triangle at the vertex ${{ angle_at }}$: the angle between the two sides that meet at ${{ angle_at }}$, measured inside the triangle. Give it **in degrees**, as a number between $0$ and $180$.

It is not a round number.

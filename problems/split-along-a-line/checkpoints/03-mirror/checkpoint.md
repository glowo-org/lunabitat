---
title: The other side
kind: answer
fields: [m, q]
label_m: "The mirror image $m$ of $v = {{ v | tex }}$ across the line through the origin along $d = {{ d | tex }}$"
label_q: "The mirror image ${{ X_name }}'$ of ${{ X_name }} = ({{ X | join(', ') }})$ across the line through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$"
---
## A mirror on the line

Put a mirror on a line. A point and its **mirror image** are on the same perpendicular to the line, on opposite sides, at the same distance from it.{% if dim == 3 %} In 3D, this is a half turn about the line.{% endif %}

![A point (orange) and its mirror image (teal). The line cuts the segment between them into two equal halves, at a right angle.](figure:mirror_idea)

## The vector

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

Give the mirror image $m$ of $v$ across the line through the origin along $d$: the vector whose tip is the image of the tip of $v$.

## The point

{% if mode == "forward" -%}
The line passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$, and the point is $Q = ({{ Q | join(', ') }})$, as before. Give the mirror image $Q'$ of $Q$ across this line.
{%- else -%}
The line still passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$. The point is a new one, and its foot is not given: $R = ({{ X | join(', ') }})$. Give the mirror image $R'$ of $R$ across this line.
{%- endif %}

![The line through $A$ and $B$, and ${{ X_name }}$.{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$.{% endif %}](figure:your_point)

## What to submit

- $m$: its {{ dim }} entries, first coordinate at the top.
- ${{ X_name }}'$: its {{ dim }} coordinates, first coordinate at the top.

{% if mode == "forward" -%}
<!-- hints -->
Look at your split $v = p + r$. On the way from $v$ to its mirror image, what happens to each of the two pieces?

<!-- hint -->
For $Q'$: the foot of the perpendicular from $Q$ is halfway between $Q$ and $Q'$. You know this foot from the distance: it is $A$ plus the shadow of $Q - A$ on the line.
<!-- /hints -->
{%- else -%}
<!-- hints -->
Look at your split $v = p + r$. On the way from $v$ to its mirror image, what happens to each of the two pieces?

<!-- hint -->
For $R'$: the line misses the origin, but it passes through $A$. Measure everything from $A$, and this becomes your first mirror question with other vectors. At the end, add $A$ back.
<!-- /hints -->
{%- endif %}

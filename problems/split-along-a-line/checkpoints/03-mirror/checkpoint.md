---
title: The other side
kind: answer
fields: [m, q]
label_m: "The mirror image $m$ of $v = {{ v | tex }}$ across the line through the origin along $d = {{ d | tex }}$"
label_q: "The mirror image ${{ X_name }}'$ of ${{ X_name }} = ({{ X | join(', ') }})$ across the line through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$"
---
## A mirror on the line

Put a mirror on a line. A point and its **mirror image** are on the same perpendicular to the line, on opposite sides, at the same distance from it. A point of the line is its own image.{% if dim == 3 %} In 3D, this is a half turn about the line.{% endif %}

![A point (orange) and its mirror image (teal), with numbers of their own. The segment between them meets the line at a right angle, and the line cuts it into two equal halves.](figure:mirror_idea)

## The vector

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

The line is the one through the origin along $d$. Give the mirror image $m$ of $v$ across it: the vector whose tip is the image of the tip of $v$.

## The point

{% if mode == "forward" -%}
The line passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$, and the point is $Q = ({{ Q | join(', ') }})$, all as before. Give the mirror image $Q'$ of $Q$ across this line.
{%- else -%}
The line still passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$. For your $Q$ the foot $F$ was given, so its image is quick to find. Here is another point, and you know nothing else about it: $R = ({{ X | join(', ') }})$. Give the mirror image $R'$ of $R$ across this line.
{%- endif %}

![Your $v$ (orange), $d$ (blue) and the line along $d$.{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$, straight above or below it.{% endif %}](figure:your_vectors)

![The line through $A$ and $B$, and ${{ X_name }}$.{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$, straight above or below it.{% endif %}](figure:your_point)

## What to submit

- $m$: its {{ dim }} entries, first coordinate at the top.
- ${{ X_name }}'$: its {{ dim }} coordinates, first coordinate at the top.

## Note

Think about which piece of the split a mirror changes, and which piece it leaves alone.

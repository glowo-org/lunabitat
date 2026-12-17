---
title: What is left over
kind: answer
fields: [r, dist]
label_r: "The part $r$ of $v = {{ v | tex }}$ that is orthogonal to $d = {{ d | tex }}$"
label_dist: "The distance from $Q = ({{ (Q_t if mode == 'reverse' else Q) | join(', ') }})$ to the line through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$"
---
## The other piece

The same vectors as before:

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

![Your $v$ and $d$, and the shadow $p$ you found (purple).{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$, straight above or below it.{% endif %}{% if short_known %} $p$ is short here: $v$ is nearly at a right angle to $d$.{% endif %}](figure:known_split)

You found the shadow $p$. Now give the other piece of the split $v = p + r$: the part $r$, with $r \cdot d = 0$.

## A point and a line

A line in an image rarely passes through the origin. The usual question about it is: how far is this point from the line?

The **distance** from a point to a line is the distance to the nearest point of the line. That nearest point is the **foot of the perpendicular**: the segment from the foot to the point meets the line at a right angle.

{% if mode == "forward" -%}
Your line passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$. The point is $Q = ({{ Q | join(', ') }})$.

![The line through $A$ and $B$, and the point $Q$.{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$, straight above or below it.{% endif %}](figure:your_line)
{%- else -%}
Your line passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$. The point is $Q = ({{ Q_t | join(', ') }})$, but one of its coordinates has been lost: you only know it is some number $t$. What you do know is the foot of the perpendicular from $Q$ to the line: $F = ({{ F | join(', ') }})$.

![The line through $A$ and $B$, and the foot $F$. While $t$ is unknown, $Q$ can be anywhere on the dashed orange line.{% if dim == 3 %} The gray dashed lines join each point to the floor, the plane $z = 0$, straight above or below it.{% endif %}](figure:your_line)
{%- endif %}

How far is $Q$ from the line?

## What to submit

- $r$: its {{ dim }} entries, first coordinate at the top.
- The distance: one number, never negative.

{% if mode == "forward" -%}
## Note

Checkpoint 1 was about a line through the origin. If you move every point by the same vector, no distance changes.
{%- endif %}

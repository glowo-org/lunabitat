---
title: What is left over
kind: answer
fields: [r, dist]
label_r: "The part $r$ of $v = {{ v | tex }}$ that is orthogonal to $d = {{ d | tex }}$"
label_dist: "The distance from $Q = ({{ (Q_t if mode == 'reverse' else Q) | join(', ') }})$ to the line through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$"
---
## The other piece

You found the shadow $p$ of $v$ on $d$. Now give the other piece of the split $v = p + r$: the part $r$, with $r \cdot d = 0$. The vectors are the same:

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

## A point and a line

The **distance** from a point to a line is the distance to the nearest point of the line, the **foot of the perpendicular**: the segment from the foot to the point meets the line at a right angle.

{% if mode == "forward" -%}
Your line passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$. The point is $Q = ({{ Q | join(', ') }})$.

![The line through $A$ and $B$, and the point $Q$.{% if dim == 3 %} The dashed lines join each point to the floor, the plane $z = 0$.{% endif %}](figure:your_line)
{%- else -%}
Your line passes through $A = ({{ A | join(', ') }})$ and $B = ({{ B | join(', ') }})$. The point is $Q = ({{ Q_t | join(', ') }})$, but one of its coordinates has been lost: it is some number $t$. You do know the foot of the perpendicular from $Q$ to the line: $F = ({{ F | join(', ') }})$.

![The line through $A$ and $B$, and the foot $F$. While $t$ is unknown, $Q$ can be anywhere on the dashed orange line.{% if dim == 3 %} The gray dashed lines join each point to the floor, the plane $z = 0$.{% endif %}](figure:your_line)
{%- endif %}

## What to submit

- $r$: its {{ dim }} entries, first coordinate at the top.
- The distance from $Q$ to the line: one number, never negative.

{% if mode == "forward" -%}
<!-- hints -->
For the distance: you have just split a vector into its shadow and the rest. Could this distance be the length of such a rest? Then you need no equation of the line.

<!-- hint -->
This line misses the origin, but it passes through $A$. Move everything by $-A$: no distance changes. Now what plays the role of $v$, and what plays the role of $d$?
<!-- /hints -->
{%- else -%}
<!-- hints -->
For the distance, find $t$ first. You know $F$, the foot of the perpendicular. What does that tell you about the segment from $F$ to $Q$?

<!-- hint -->
That segment meets the line at a right angle, so its dot product with the direction $B - A$ is 0, and only $t$ is unknown there. Then you have $Q$, and you already have the nearest point of the line.
<!-- /hints -->
{%- endif %}

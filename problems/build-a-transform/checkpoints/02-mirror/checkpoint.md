---
title: A mirror
kind: answer
fields: [M, m]
label_M: "The matrix $M$ of the mirror in the line through the origin that {{ mirror.slope }} to the right at ${{ mirror.deg }}^\circ$ to the $x$ axis as you look at the {{ mirror.medium }}, in coordinates with $x$ to the right and $y$ {{ mirror.y }}: entry by entry as you would write it by hand"
label_m: "The mirror image of the point $({{ mirror.point | join(', ') }})$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
Flipping a photo left to right is the cheapest way to double a training set. A flip is a **mirror**, or reflection: every point jumps straight across a line, to the place as far behind the line as it was in front of it. The points on the line stay where they are.

The flips of a training pipeline use the two axes as mirror lines. Here the line is tilted. That is no harder once you ask the two questions again: where does $e_1$ go, and where does $e_2$ go?

## What a mirror does to an arrow

The mirror line passes through the origin, so the origin stays in place, and a mirror does not change lengths. So $e_1$ and $e_2$ land on the unit circle again, and you only need to find their angles.

Look at the arrow $v$ below. It is $30^\circ$ to one side of the mirror line. Its mirror image $v'$ is $30^\circ$ to the other side. A mirror keeps the angle between an arrow and the line, and changes the side.

![An arrow $v$ and its mirror image $v'$: the same angle to the purple mirror line, on opposite sides.](figure:mirror_rule)

## Your mirror

{% if mirror.frame == "paper" -%}
A sheet of squared paper, with $x$ to the right and $y$ **up**.
{%- else -%}
An image on a screen, with $x$ to the right and $y$ **down**, as pixel coordinates run, and the origin at the centre of the image.
{%- endif %}

The mirror line passes through the origin. As you look at the {{ mirror.medium }}, it **{{ mirror.slope }} to the right**, at ${{ mirror.deg }}^\circ$ to the $x$ axis.

![Your {{ mirror.medium }}, with $y$ {{ mirror.y }}. Left: the mirror line, $e_1$ and $e_2$ on the unit circle. Right: the point $Q$.](figure:your_mirror)

## Task

1. Write the matrix $M$ of this mirror: the matrix for which $Mx$ is the mirror image of the point $x$, for every $x$.
2. What is the mirror image of the point $Q = ({{ mirror.point | join(", ") }})$?

## What to submit

- $M$, entry by entry as you would write it by hand: the form shows two rows of two boxes.
- The mirror image of $Q$: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

Every entry has an exact form, with $\sqrt{3}$ in it where needed.

## Note

For each basis arrow, find its angle to the line, then put its image at the same angle on the other side. If your sketch is right, the cosines and sines of checkpoint 1 are all you need.

---
title: "Determinant: the warp and an area"
kind: answer
skills: [determinant]
fields: [area, factor]
label_area: "The signed area of the parallelogram that $G = {{ G | tex }}$ makes of the box with the corners $({{ box[0] | join(', ') }})$, $({{ box[1] | join(', ') }})$, $({{ box[2] | join(', ') }})$, $({{ box[3] | join(', ') }})$, its corners taken in this order: positive when they turn the same way as $(0, 0)$, $(1, 0)$, $(0, 1)$"
label_factor: "The number by which every signed area is multiplied when the warp $G$ is followed by a scaling of the output by the factor ${{ zoom_tex }}$"
---
The warp of checkpoint 1, with both of its rows:

$$
G = {{ G | tex }}
$$

It sends the point $z = (x, y)$ of the source to $A z + t$ in the output: $A$ is the first two columns of $G$, and $t$ is its last column.

## Signed areas

The area of a polygon gets a sign from the order in which its corners are listed. It is **positive** when the corners turn the same way as $(0, 0)$, $(1, 0)$, $(0, 1)$, and **negative** when they turn the other way. This rule does not depend on which way the $y$ axis is drawn.

## A box

A detector has drawn a box on the source image. It lists the corners in this order:

$$
({{ box[0] | join(", ") }}) \qquad ({{ box[1] | join(", ") }}) \qquad ({{ box[2] | join(", ") }}) \qquad ({{ box[3] | join(", ") }})
$$

![The box, its corners numbered in the order of the list. The arrows go round it in that order.](figure:your_box)

The warp sends the four corners to the corners of a parallelogram in the output, in the same order.

## A preview

For a preview, the output is then scaled by the factor ${{ zoom_tex }}$: every coordinate of every output point is multiplied by ${{ zoom_tex }}$.

## What to submit

- The signed area of the parallelogram, its corners in the order of the list.
- The number by which the two steps together, the warp and then the scaling, multiply every signed area.

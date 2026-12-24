---
title: Reading a matrix
kind: answer
fields: [scale_A, angle_A, scale_B, angle_B]
label_scale_A: "The factor by which $A = {{ read.A | tex }}$ multiplies every length"
label_angle_A: "The angle by which $A$ turns the plane, in degrees between $-180$ and $180$, positive when the turn is {{ read.sense }} as you look at the {{ read.medium }} ($x$ to the right, $y$ {{ read.y }})"
label_scale_B: "The factor by which $B = {{ read.B | tex }}$ multiplies every length"
label_angle_B: "The angle by which $B$ turns the plane, in degrees between $-180$ and $180$, positive when the turn is {{ read.sense }} as you look at the {{ read.medium }}"
---
A tracker matches a few points on an object between two frames of a video, and fits a turn, a scale and a shift to the way they moved. OpenCV's `cv2.estimateAffinePartial2D` does this. Leave out the shift, and what it returns is a matrix of this shape:

$$
\begin{bmatrix} a & -b \\ b & a \end{bmatrix}
$$

Whatever $a$ and $b$ are (as long as they are not both 0), such a matrix does two things at once. It **turns** the plane about the origin by some angle, and it **scales** it: every length is multiplied by the same positive factor. The tracker wants that angle and that factor. You cannot see them at once in the four numbers, but the columns hold them.

## Your matrices

$$
A = {{ read.A | tex }} \qquad B = {{ read.B | tex }}
$$

{% if read.frame == "paper" -%}
Both act on the coordinates of squared paper, with $x$ to the right and $y$ **up**.
{%- else -%}
Both act on pixel coordinates, with $x$ to the right and $y$ **down**.
{%- endif %}

![The columns of $A$ and of $B$ as arrows, with $y$ {{ read.y }}. Right: the sense this page counts as positive.](figure:your_matrices)

## Task

For each of the two matrices, find

1. its **scale**: the factor by which it multiplies every length;
2. its **angle**: how far it turns the plane, in degrees, between $-180^\circ$ and $180^\circ$. A turn counts as **positive when it is {{ read.sense }}** as you look at the {{ read.medium }}, and as negative when it is {{ read.other_sense }}.

## What to submit

Four numbers: the scale and the angle of $A$, then the scale and the angle of $B$.

The scales have exact forms. The angles are not round numbers: type each one as an exact expression, or as a decimal with at least three digits after the point.

<!-- hints -->
$e_1$ before and after: what changed?

<!-- hint -->
The blue arrows in the picture: do your angles agree with them?

<!-- hint -->
Which way round is positive on your page?
<!-- /hints -->

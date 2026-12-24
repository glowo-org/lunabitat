---
title: A turn
kind: answer
fields: [R, k]
label_R: "The matrix $R$ of the turn about the origin by ${{ turn.deg }}^\circ$, {{ turn.sense }} as you look at the {{ turn.medium }}, in coordinates with $x$ to the right and $y$ {{ turn.y }}: entry by entry as you would write it by hand"
label_k: "Where the point $({{ turn.point | join(', ') }})$ is after the turn: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
The first map is a **turn** about the origin, also called a rotation. The place where $e_1 = (1, 0)$ lands is the first column of its matrix, and the place where $e_2 = (0, 1)$ lands is the second.

A turn does not change lengths, so both land on the [unit circle](concept:unit-circle). The point of that circle at the angle $\alpha$, measured from the positive $x$ axis **towards the positive $y$ axis**, is $(\cos\alpha, \sin\alpha)$.

## Example

On squared paper, with $y$ up, a quarter turn counter-clockwise takes $e_1$ to $(0, 1)$ and $e_2$ to $(-1, 0)$. Side by side, the two landing points are its matrix:

$$
\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
$$

![The quarter turn: $e_1$ lands on $(0, 1)$ and $e_2$ on $(-1, 0)$. The faint arrows show where they were.](figure:example_quarter)

## Your turn

{% if turn.frame == "paper" -%}
A sheet of squared paper, with $x$ to the right and $y$ **up**.

The sheet turns about the origin by ${{ turn.deg }}^\circ$, **{{ turn.sense }}** as you look at it.
{%- else -%}
An image on a screen, with $x$ to the right and $y$ **down**, as pixel coordinates run. The origin has been put at the centre of the image.

A training pipeline turns the image about its centre by ${{ turn.deg }}^\circ$, **{{ turn.sense }}** as you look at the screen.
{%- endif %}

![Your {{ turn.medium }}, with $y$ {{ turn.y }}. Left: $e_1$, $e_2$ and the unit circle; the gray arrow shows only which way the turn goes, not how far. Right: the point $K$.](figure:your_turn)

## Task

1. Write the matrix $R$ of this turn: the matrix for which $Rx$ is the place of the point $x$ after the turn, for every $x$.
2. {% if turn.frame == "paper" %}A point is marked on the sheet{% else %}A keypoint is labelled in the image{% endif %} at $K = ({{ turn.point | join(", ") }})$. Where is it after the turn?

## What to submit

- $R$, entry by entry as you would write it by hand: the form shows two rows of two boxes.
- The place of $K$ after the turn: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box.

Every entry has an exact form, with $\sqrt{3}$ in it where needed.

## Note

A sketch is the whole computation: the circle, and the two arrows before and after the turn. Draw the axes the way this page shows them, and turn the arrows the way the gray arrow goes.

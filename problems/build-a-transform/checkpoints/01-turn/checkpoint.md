---
title: A turn
kind: answer
fields: [R, k]
label_R: "The matrix $R$ of the turn about the origin by ${{ turn.deg }}^\circ$, {{ turn.sense }} as you look at the {{ turn.medium }}, in coordinates with $x$ to the right and $y$ {{ turn.y }}: entry by entry as you would write it by hand"
label_k: "Where the point $({{ turn.point | join(', ') }})$ is after the turn: its $x$ coordinate in the top box, its $y$ coordinate in the bottom box"
---
*Where the Basis Lands* ended with a promise: a turn, a mirror and a slant each have a matrix with two rows and two columns, and you can find it without remembering a formula. You ask one question twice.

- Where does $e_1 = (1, 0)$ go? That is the first column.
- Where does $e_2 = (0, 1)$ go? That is the second column.

In this checkpoint you ask it of a **turn** about the origin, also called a rotation.

## The unit circle

Both basis vectors have length 1, and a turn about the origin does not change lengths. So after the turn, $e_1$ and $e_2$ are still on the circle of radius 1 around the origin. You only need to find how far round the circle each one has moved.

On that circle, measure angles from the positive $x$ axis **towards the positive $y$ axis**. The point at the angle $\alpha$ is

$$
(\cos\alpha,\ \sin\alpha)
$$

![On squared paper, with $y$ up: the point at the angle $\alpha$ has $\cos\alpha$ as its $x$ and $\sin\alpha$ as its $y$.](figure:circle_angle)

So $e_1$ is at $0^\circ$ and $e_2$ at $90^\circ$. On squared paper, with $y$ up, angles counted this way grow counter-clockwise, as in every mathematics textbook.

The values you need:

$$
\cos 30^\circ = \sin 60^\circ = \tfrac{\sqrt{3}}{2} \qquad \sin 30^\circ = \cos 60^\circ = \tfrac{1}{2}
$$

For angles outside the first quarter of the circle, the values are the same up to a sign. A sketch of the circle shows which sign.

## Example

On squared paper, with $y$ up, turn the sheet a quarter turn, $90^\circ$ counter-clockwise. $e_1$ pointed right and now points up: it lands on $(0, 1)$. $e_2$ pointed up and now points left: it lands on $(-1, 0)$.

![The quarter turn: $e_1$ lands on $(0, 1)$ and $e_2$ on $(-1, 0)$. The faint arrows show where they were.](figure:example_quarter)

Put the two landing points side by side, and you have the matrix of the quarter turn:

$$
\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}
$$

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

A sketch is the whole computation: the circle, the two arrows before the turn, and the two arrows after it. Draw the axes the way this page shows them, and turn the arrows the way the gray arrow goes.

---
title: Steps on the board
kind: answer
fields: [pixel, c]
label_pixel: "The pixel of the board point $({{ at | join(', ') }})$, on the board with its corner $(0, 0)$ at the pixel $o = ({{ o | join(', ') }})$ and the steps $b_1 = {{ b1 | tex }}$ and $b_2 = {{ b2 | tex }}$: its $x$ in the top box, its $y$ in the bottom box"
label_c: "The board coordinates $c$ of the pixel $q = ({{ q | join(', ') }})$ on the same board: $c_1$, the steps along $b_1$, in the top box, and $c_2$, the steps along $b_2$, in the bottom box"
---
The board names its points by **steps along, steps across**, counted from its marked corner, which is $(0, 0)$. The corner $(-1, 2)$ is 1 step backwards and 2 steps across. The point $(0.5, 0.5)$ is the centre of a square.

In the image, the corner $(0, 0)$ sits at some pixel $o$, the **origin** of the board. A step along the board moves you by a vector $b_1$, and a step across it by a vector $b_2$. So the board point $(c_1, c_2)$ is at the pixel

$$
o + c_1\,b_1 + c_2\,b_2 = o + Bc
$$

where the matrix $B$ has $b_1$ and $b_2$ as its columns.

![An example, with $o = (12, 9)$, $b_1 = (2, 1)$ and $b_2 = (-2, 2)$. The corner $(1, 2)$ of the board is at the pixel $(12, 9) + 1\,(2, 1) + 2\,(-2, 2) = (10, 14)$.](figure:example_board)

## Coordinates in a basis

Two vectors of the plane that do not lie on one line are a **basis** of the plane: exactly one walk along them leads from $o$ to each pixel. The two numbers of that walk, $c = (c_1, c_2)$, are the **coordinates** of the pixel **in the basis** $b_1$, $b_2$, counted from the origin $o$.

The $x$ and $y$ of a pixel are coordinates too, in the **standard basis** $(1, 0)$, $(0, 1)$. So one point has two addresses: the green corner is $(10, 14)$ for the image and $(1, 2)$ for the board.

## Task

Your board:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }}
$$

![Your board in the image: its origin $o$, its two steps, and the pixel $q$. The grid of the board is not drawn.](figure:your_board)

1. Find the pixel of the board point $({{ at | join(', ') }})$.
2. Find the board coordinates of the pixel $q = ({{ q | join(', ') }})$: the numbers with $o + c_1\,b_1 + c_2\,b_2 = q$. A pixel can lie between the corners, so they may be fractions.

## What to submit

- The pixel of the first question: its $x$ in the top box, its $y$ in the bottom box.{% if board == 'centre' %} A coordinate of this pixel can be a half: type it as `27/2` or as `13.5`.{% endif %}
- The coordinates $c$ of the second question: $c_1$ in the top box, $c_2$ in the bottom box. Type a fraction as it is, for example `7/3`.

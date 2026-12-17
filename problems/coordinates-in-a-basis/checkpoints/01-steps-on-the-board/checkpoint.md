---
title: Steps on the board
kind: answer
fields: [pixel, c]
label_pixel: "The pixel of the board point $({{ at | join(', ') }})$, on the board with its corner $(0, 0)$ at the pixel $o = ({{ o | join(', ') }})$ and the steps $b_1 = {{ b1 | tex }}$ and $b_2 = {{ b2 | tex }}$: its $x$ in the top box, its $y$ in the bottom box"
label_c: "The board coordinates $c$ of the pixel $q = ({{ q | join(', ') }})$ on the same board: $c_1$, the steps along $b_1$, in the top box, and $c_2$, the steps along $b_2$, in the bottom box"
---
Look at the board of the first page again, this time with its numbers.

![The example board in the image. Its marked corner is at the pixel $o = (12, 9)$. One step along the board is $b_1$, and one step across it is $b_2$. The walk leads to the corner $(1, 2)$ of the board: one step along $b_1$, then two along $b_2$.](figure:example_board)

## From the board to the image

The board names its points in its own way: **steps along, steps across**, counted from the marked corner in its middle. That corner is $(0, 0)$. The corner $(1, 2)$ is 1 step along and 2 steps across. The corner $(-1, 2)$ is 1 step backwards and 2 steps across.

In the image, the corner $(0, 0)$ sits at some pixel $o$. Call it the **origin** of the board. A step along the board moves you by a vector $b_1$, and a step across it by a vector $b_2$. On the example board

$$
o = (12, 9) \qquad b_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix} \qquad b_2 = \begin{bmatrix} -2 \\ 2 \end{bmatrix}
$$

So the board point $(c_1, c_2)$ is at the pixel

$$
o + c_1\,b_1 + c_2\,b_2
$$

For the corner $(1, 2)$ of the picture, that is

$$
\begin{bmatrix} 12 \\ 9 \end{bmatrix} + 1 \begin{bmatrix} 2 \\ 1 \end{bmatrix} + 2 \begin{bmatrix} -2 \\ 2 \end{bmatrix} = \begin{bmatrix} 10 \\ 14 \end{bmatrix}
$$

You know this walk. It is a linear combination of $b_1$ and $b_2$, as in *Mixing Two Colours*. It is also a matrix times a vector, as in *Where the Basis Lands*: put the two steps side by side as the columns of a matrix $B$, and the walk is $Bc$.

$$
B = \begin{bmatrix} 2 & -2 \\ 1 & 2 \end{bmatrix} \qquad \text{pixel} = o + Bc
$$

The numbers $c_1$ and $c_2$ do not have to be whole. The board point $(0.5, 0.5)$ is the centre of a square: half a step along, half a step across.

## A basis, and coordinates in it

Two vectors of the plane that do not lie on one line are called a **basis** of the plane. *Mixing Two Colours* showed what such a pair can do: their slanted grid covers the whole plane, and every point has exactly one place on it. Start the grid at $o$, and you get two facts.

- Every pixel can be reached from $o$ by a walk along $b_1$ and $b_2$.
- Only one walk leads there.

The two numbers of that walk, $c = (c_1, c_2)$, are the **coordinates** of the pixel **in the basis** $b_1$, $b_2$, counted from the origin $o$.

The $x$ and $y$ of a pixel are coordinates of the same kind. They count steps along $e_1 = (1, 0)$ and $e_2 = (0, 1)$ from the corner of the image. These two vectors are the **standard basis**. So one point has two addresses: the green corner is $(10, 14)$ for the image and $(1, 2)$ for the board. Neither address is more true than the other. Each one fits a different grid.

## From the image to the board

Now the other direction. A detector reports a pixel $q$. Where is it on the board? This time the pixel is known and $c$ is the unknown:

$$
o + c_1\,b_1 + c_2\,b_2 = q \qquad \text{or} \qquad Bc = q - o
$$

Do it in two steps.

1. Take the origin away. The vector $q - o$ is the way from the marked corner to the pixel.
2. Find the two coefficients of that way, as in *Mixing Two Colours*: the $x$ entries give one equation, and the $y$ entries give another.

On the example board, take the pixel $q = (17, 10)$. The way to it is $q - o = (5, 1)$, and the two equations are

$$
2c_1 - 2c_2 = 5 \qquad c_1 + 2c_2 = 1
$$

Add them: $3c_1 = 6$, so $c_1 = 2$. Then the second equation gives $c_2 = -\tfrac{1}{2}$. The pixel is 2 steps along and half a step backwards across: halfway between the corners $(2, -1)$ and $(2, 0)$.

Always check by walking forward again: $(12, 9) + 2\,(2, 1) - \tfrac{1}{2}\,(-2, 2) = (17, 10)$.

## Task

Your board:

$$
o = ({{ o | join(', ') }}) \qquad b_1 = {{ b1 | tex }} \qquad b_2 = {{ b2 | tex }}
$$

![Your board in the image: its origin $o$, its two steps, and the pixel $q$. The grid of the board is not drawn.](figure:your_board)

1. Find the pixel of the board point $({{ at | join(', ') }})$.{% if board == 'centre' %} It is the centre of a square.{% endif %}
2. Find the board coordinates of the pixel $q = ({{ q | join(', ') }})$. A pixel can lie between the corners, so the coordinates may be fractions.

## What to submit

- The pixel of the first question: its $x$ in the top box, its $y$ in the bottom box.{% if board == 'centre' %} A coordinate of this pixel can be a half: type it as `27/2` or as `13.5`.{% endif %}
- The coordinates $c$ of the second question: $c_1$ in the top box, $c_2$ in the bottom box. Type a fraction as it is, for example `7/3`.

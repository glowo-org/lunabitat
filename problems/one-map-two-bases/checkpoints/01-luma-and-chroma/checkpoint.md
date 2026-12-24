---
title: Into luma and chroma
kind: answer
fields: [T, c]
label_T: "The matrix $T$ that turns the RGB numbers $x$ of a pixel into its coordinates $c = Tx$ in the basis $p_1 = ({{ colour.P[0][0] }}, {{ colour.P[1][0] }}, {{ colour.P[2][0] }})$, $p_2 = ({{ colour.show.p2 | join(', ') }})$, $p_3 = ({{ colour.show.p3 | join(', ') }})$: entry by entry as you would write it on paper, a fraction as 1/2"
label_c: "The coordinates $c$ of the pixel $x = ({{ colour.x | join(', ') }})$ in that basis: $c_1$ in the top box, $c_2$ in the middle, $c_3$ at the bottom"
---
A JPEG file does not store red, green and blue. It stores one number for the brightness of a pixel, its **luma**, and two numbers for its colour, its **chroma**. Your eye sees brightness much more sharply than colour, so the two chroma numbers can be stored more coarsely and you do not notice.

Such a colour space is a **basis**. Its three basis vectors are written in RGB, with red on top, green in the middle and blue at the bottom.

## Your colour space

The basis vectors $p_1$, $p_2$, $p_3$ are the columns of

$$
P = {{ colour.P | tex }}
$$

![Each strip starts from a grey in the middle and adds less or more of one basis vector. Along $p_1$ only the brightness changes. Along $p_2$ and $p_3$ the colour changes.](figure:your_axes)

Every pixel $x$ is a combination of the three:

$$
x = c_1\,p_1 + c_2\,p_2 + c_3\,p_3 = P c
$$

The numbers $c_1$, $c_2$, $c_3$ are the coordinates of the pixel in this basis: $c_1$ is its luma, and $c_2$ and $c_3$ are its two chroma coordinates. To store a pixel, you have $x$ and need $c$.

## Task

1. Write the matrix $T$ that turns RGB numbers into coordinates in your colour space: $c = Tx$ for every pixel $x$.
2. Find the coordinates $c$ of the pixel $x = ({{ colour.x | join(", ") }})$.

## What to submit

- $T$, entry by entry as you would write it on paper: three rows of three boxes. Type a fraction as `1/2`.
- $c$: the luma $c_1$ in the top box, then $c_2$ and $c_3$.

Both must be exact.

## Note

Solve $Pc = x$ by [elimination](concept:elimination), as in *Three Matches, One Affine Map*, with the letters $r$, $g$, $b$ on the right-hand side: the numbers in front of them are the rows of $T$. You can test each row alone. The first row computes $c_1$, so it must give 1 for the pixel $p_1$, and 0 for the pixels $p_2$ and $p_3$.

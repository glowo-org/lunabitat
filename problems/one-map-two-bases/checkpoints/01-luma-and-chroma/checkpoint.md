---
title: Into luma and chroma
kind: answer
fields: [T, c]
label_T: "The matrix $T$ that turns the RGB numbers $x$ of a pixel into its coordinates $c = Tx$ in the basis $p_1 = ({{ colour.P[0][0] }}, {{ colour.P[1][0] }}, {{ colour.P[2][0] }})$, $p_2 = ({{ colour.show.p2 | join(', ') }})$, $p_3 = ({{ colour.show.p3 | join(', ') }})$: entry by entry as you would write it on paper, a fraction as 1/2"
label_c: "The coordinates $c$ of the pixel $x = ({{ colour.x | join(', ') }})$ in that basis: $c_1$ in the top box, $c_2$ in the middle, $c_3$ at the bottom"
---
## Brightness and colour, kept apart

A JPEG file does not store red, green and blue. Neither does a video. They store one number for the brightness of a pixel, its **luma**, and two numbers for its colour, its **chroma**. OpenCV converts an image to such a space with `cv2.cvtColor`.

There are two reasons for this. Your eye sees brightness much more sharply than colour, so a codec can store the two chroma numbers more coarsely and you do not notice. And many operations change only one of the two: sharpening works on the brightness, and a change of saturation works on the colour.

A luma-chroma space is a **basis** of colour space. Here is a real one, called YCoCg. Its three basis vectors, written in RGB (red on top, green in the middle, blue at the bottom), are

$$
p_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} \qquad p_2 = \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix} \qquad p_3 = \begin{bmatrix} -1 \\ 1 \\ -1 \end{bmatrix}
$$

![The three axes of YCoCg. Each strip starts from a grey in the middle and adds more or less of one basis vector. Along $p_1$ only the brightness changes. Along $p_2$ and $p_3$ the colour changes.](figure:example_axes)

Look at the first strip. $p_1$ adds the same amount to all three channels, so it is the grey axis. The other two take from some channels what they give to others: $p_2$ runs from blue to orange, and $p_3$ from magenta to green.

Every pixel $x$ is a combination of the three:

$$
x = c_1\,p_1 + c_2\,p_2 + c_3\,p_3
$$

The numbers $c_1$, $c_2$, $c_3$ are the coordinates of the pixel in this basis, as in *A Grid of Your Own*. $c_1$ is its luma, and $c_2$ and $c_3$ are its two chroma coordinates.

## One matrix for each direction

Write the basis vectors as the columns of a matrix $P$. Then the combination above is a matrix times a vector:

$$
x = P c \qquad P = \begin{bmatrix} 1 & 1 & -1 \\ 1 & 0 & 1 \\ 1 & -1 & -1 \end{bmatrix}
$$

So $P$ takes coordinates and gives RGB numbers. A codec needs the other direction first: RGB numbers go in, and coordinates come out. That is the work of the inverse:

$$
c = P^{-1} x
$$

To find $P^{-1}$, solve $Pc = x$ once for all pixels: keep the letters $r$, $g$, $b$ on the right-hand side and eliminate, as in *Three Matches, One Affine Map*. For YCoCg the three equations are

$$
c_1 + c_2 - c_3 = r \qquad c_1 + c_3 = g \qquad c_1 - c_2 - c_3 = b
$$

Add the first and the third: $2c_1 - 2c_3 = r + b$. The second says $c_3 = g - c_1$. Together they give $c_1$, and then the rest:

$$
c_1 = \tfrac14 r + \tfrac12 g + \tfrac14 b \qquad c_2 = \tfrac12 r - \tfrac12 b \qquad c_3 = -\tfrac14 r + \tfrac12 g - \tfrac14 b
$$

You find these formulas in the description of a colour space. The numbers in front of $r$, $g$ and $b$ are the rows of the inverse:

$$
P^{-1} = \begin{bmatrix} \tfrac14 & \tfrac12 & \tfrac14 \\[0.35em] \tfrac12 & 0 & -\tfrac12 \\[0.35em] -\tfrac14 & \tfrac12 & -\tfrac14 \end{bmatrix}
$$

For example, the pixel $x = (7, 6, 1)$ has the coordinates $c = (5, 3, 1)$. You can check it in the easy direction: $5\,p_1 + 3\,p_2 + p_3 = (5 + 3 - 1,\ 5 + 1,\ 5 - 3 - 1) = (7, 6, 1)$.

## Your colour space

Your basis has the same grey axis and two other chroma directions:

$$
P = {{ colour.P | tex }}
$$

![The three axes of your colour space, drawn like those of YCoCg: the columns $p_1$, $p_2$ and $p_3$ of your $P$.](figure:your_axes)

Its entries are whole numbers, so it is rougher than the colour space of a real codec. You work with it in exactly the same way.

## Task

![Your pixel. The square shows its colour at full brightness, and the bars are its three numbers.](figure:your_pixel)

1. Write the matrix $T$ that turns RGB numbers into coordinates in your colour space: $c = Tx$ for every pixel $x$.
2. Find the coordinates $c$ of the pixel $x = ({{ colour.x | join(", ") }})$.

## What to submit

- $T$, entry by entry as you would write it on paper: the form shows three rows of three boxes. Type a fraction as `1/2`.
- $c$: the luma $c_1$ in the top box, then $c_2$ and $c_3$.

Both must be exact.

## Note

You can test one row of $T$ without the others. The first row computes $c_1$. So it must give 1 for the pixel $p_1$, whose coordinates are $(1, 0, 0)$, and 0 for the pixels $p_2$ and $p_3$.

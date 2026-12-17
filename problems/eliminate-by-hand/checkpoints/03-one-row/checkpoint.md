---
title: One row of the map
kind: answer
fields: [z, abc]
label_z: "The right-hand side $z$ after the elimination: $x' = {{ xs | tex }}$ taken through the three row operations, top entry in the top box"
label_abc: "The first row of the map: $a$ in the top box, $b$ in the middle, $c$ in the bottom"
---
The system for the first row of the map is

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = x' \qquad M = {{ M | tex }} \qquad x' = {{ xs | tex }}
$$

Here $x'$ lists the $x$ coordinates of the three landing points. So far you have worked on $M$ alone, and you found

$$
U = {{ show.U | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

## The right-hand side goes along

Each row of $M$ is the left side of one equation, and the entry of $x'$ next to it is the right side. When you subtract a multiple of one equation from another, you subtract on both sides. So the right-hand side goes through the same three steps as the matrix, in the same order and with the same multipliers:

$$
\text{row 2} - \ell_{21} \cdot \text{row 1} \qquad \text{row 3} - \ell_{31} \cdot \text{row 1} \qquad \text{row 3} - \ell_{32} \cdot \text{row 2}
$$

Here a row of the right-hand side is a single number. Call what comes out $z$.

![Left: $M$ with $x'$ beside it (green). Right: after the same three steps, $U$ with $z$ beside it. Finding the three numbers of $z$ is your first task.](figure:rhs_goes_along)

The system

$$
U \begin{bmatrix} a \\ b \\ c \end{bmatrix} = z
$$

has the same solution as the one you started from.

## Back substitution

A triangular system is solved one unknown at a time. Go back to the example of the first checkpoint. The step $\text{row 2} - 6 \cdot \text{row 1}$ took its right-hand side from $(7, 45)$ to $(7,\ 45 - 6 \cdot 7) = (7, 3)$, and left the system

$$
2a + b = 7 \qquad b = 3
$$

The last equation holds one unknown, and it says $b = 3$. Put that value into the equation above, and it holds one unknown as well: $2a = 7 - 3$, so $a = 2$. This is **back substitution**: solve the last equation, carry its value up into the one above, solve that, and go on to the top. Each equation ends with a division by its pivot.

![Back substitution on your $U$, one row at a time. The shaded row has one unknown left: its pivot (blue) multiplies it. The other entries of that row are gray: zeros, or numbers that multiply unknowns you already know.](figure:back_order)

## Task

Take $x'$ through the elimination to get $z$. Then solve the system with the matrix $U$ and the right-hand side $z$ by back substitution.

## What to submit

- $z$, top entry in the top box.
- The first row of the map: $a$ in the top box, $b$ in the middle, $c$ in the bottom.

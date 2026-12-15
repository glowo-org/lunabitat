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

where $x'$ lists the $x$ coordinates of the three landing points. So far you have worked on $M$ alone, and found

$$
U = {{ show.U | tex }} \qquad \ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

## The right-hand side goes along

A row of $M$ is the left side of an equation, and the entry of $x'$ beside it is the right side. Subtracting a multiple of one equation from another subtracts on both sides. So the right-hand side goes through the same three operations as the matrix, in the same order and with the same multipliers:

$$
\text{row 2} - \ell_{21} \cdot \text{row 1} \qquad \text{row 3} - \ell_{31} \cdot \text{row 1} \qquad \text{row 3} - \ell_{32} \cdot \text{row 2}
$$

where a row is now a single entry of the right-hand side. Call what comes out $z$. The system

$$
U \begin{bmatrix} a \\ b \\ c \end{bmatrix} = z
$$

has the same solution as the one you started from.

## Back substitution

A triangular system is solved one unknown at a time. In the example of checkpoint 1 the step $\text{row 2} - 3 \cdot \text{row 1}$ took the right-hand side from $(7, 27)$ to $(7,\ 27 - 3 \cdot 7) = (7, 6)$, and left the system

$$
2a + b = 7 \qquad 2b = 6
$$

The last equation holds one unknown: $b = 3$. Put that value into the equation above, and it holds one unknown as well: $2a = 7 - 3$, so $a = 2$. This is **back substitution**: solve the last equation, carry its value into the one above, solve that, and go on to the top. Every equation ends with a division by its pivot.

## Task

Take $x'$ through the elimination to get $z$. Then solve the system with the matrix $U$ and the right-hand side $z$ by back substitution.

## What to submit

- $z$, top entry in the top box.
- The first row of the map: $a$ in the top box, $b$ in the middle, $c$ in the bottom.

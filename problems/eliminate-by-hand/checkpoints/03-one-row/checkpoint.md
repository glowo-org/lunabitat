---
title: One row of the map
kind: answer
fields: [z, abc]
label_z: "The right-hand side $z$ after the elimination: $x' = {{ xs | tex }}$ taken through the three row operations, top entry in the top box"
label_abc: "The first row of the map: $a$ in the top box, $b$ in the middle, $c$ in the bottom"
---
The system for the first row of the map has the $x$ coordinates of the three landing points on its right:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = x' = {{ xs | tex }}
$$

So far you worked on $M$ alone. But when you subtract one equation from another, you subtract on both sides. So the right-hand side goes through the same three steps, in the same order and with the same multipliers:

$$
\text{row 2} - \ell_{21} \cdot \text{row 1} \qquad \text{row 3} - \ell_{31} \cdot \text{row 1} \qquad \text{row 3} - \ell_{32} \cdot \text{row 2}
$$

$$
\ell_{21} = {{ show.l21 }} \qquad \ell_{31} = {{ show.l31 }} \qquad \ell_{32} = {{ show.l32 }}
$$

Here a row is a single number. Call what comes out $z$.

![Left: $M$ with $x'$ beside it (green). Right: after the three steps, $U$ with $z$ beside it. This system has the same solution.](figure:rhs_goes_along)

## Back substitution

The example of checkpoint 1 ended with

$$
2a + b = 7 \qquad b = 3
$$

The last equation gives ${b = 3}$. Put that into the one above, and it holds a single unknown as well: ${2a = 7 - 3}$, so ${a = 2}$. This is **back substitution**: solve the last equation, carry its value up, solve the next one, and go on to the top.

## What to submit

- $z$, top entry in the top box.
- The first row of the map, from $U$ and $z$ by back substitution: $a$ in the top box, $b$ in the middle, $c$ in the bottom.

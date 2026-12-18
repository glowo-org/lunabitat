---
title: With orthonormal columns
kind: answer
fields: [Q, R, c, w]
label_Q: "The matrix $Q$ of $A = QR$ for $A = {{ two.A | tex }}$, by Gram–Schmidt with the first column first: three rows of two boxes"
label_R: "The triangular matrix $R$ of $A = QR$, with a positive diagonal: two rows of two boxes"
label_c: "The right-hand side $Q^\top b$ of $R\,w = Q^\top b$ for $b = {{ two.b | tex }}$: $q_1 \cdot b$ in the top box, $q_2 \cdot b$ in the bottom box"
label_w: "The amounts $w$ of the fit $A\,w \approx b$, from $R\,w = Q^\top b$: $w_1$ in the top box, $w_2$ in the bottom box"
---
## The same plane, better arrows

The trouble of the last checkpoint came from one number: $a_1 \cdot a_2$ is not 0. But the projection belongs to the plane, not to the two arrows that you happened to describe it with. Any two arrows that span the same plane give the same $P$. So choose better ones.

You know how to make them. Gram–Schmidt, from *Six Numbers, One Rotation*, takes $a_1$ and $a_2$ and gives two arrows of length 1 at a right angle:

$$
q_1 = \frac{a_1}{\lVert a_1 \rVert} \qquad u_2 = a_2 - (q_1 \cdot a_2)\,q_1 \qquad q_2 = \frac{u_2}{\lVert u_2 \rVert}
$$

$q_1$ and $q_2$ span the plane of $a_1$ and $a_2$. Put them into the columns of a matrix $Q$. The three numbers that the method meets on its way go into a triangular matrix, and together the two matrices give $A$ back:

$$
A = QR \qquad R = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix}
$$

*Six Numbers, One Rotation* called the triangular matrix $T$, because the letter $R$ was taken by a rotation there. Everywhere else it is $R$, and the factorisation is called **QR**.

![Your two patterns and your patch again, the same as in the last checkpoint.](figure:two_given)

<!-- page -->

## What orthonormal columns do to the fit

The columns of $Q$ are orthonormal, so $Q^\top Q = I$, as in *The Transpose Leads Back*. Put $A = QR$ into the two sides of the normal equations:

$$
A^\top A = R^\top Q^\top Q\,R = R^\top R \qquad A^\top b = R^\top Q^\top b
$$

The normal equations are now $R^\top R\,w = R^\top Q^\top b$. The matrix $R^\top$ stands at the front of both sides. It has an inverse, because the diagonal of $R$ is positive. Take it away on both sides:

$$
R\,w = Q^\top b
$$

Two things have become easy.

- **The right-hand side** is two dot products, $q_1 \cdot b$ and $q_2 \cdot b$.
- **The system is triangular.** Its bottom row holds one unknown. Solve it, put the result into the row above, and solve that. Nothing has to be eliminated and nothing inverted.

Here is an example. The matrices

$$
Q = \begin{bmatrix} \tfrac{3}{5} & 0 \\[0.35em] 0 & 1 \\[0.35em] \tfrac{4}{5} & 0 \end{bmatrix} \qquad R = \begin{bmatrix} 5 & 5 \\ 0 & 2 \end{bmatrix}
$$

are the factors of the $A$ with the columns $(3, 0, 4)$ and $(3, 2, 4)$. Fit the patch $b = (7, 4, 1)$.

![The example as two systems with the same solution. Left: the normal equations. Right: the triangular system, whose 0 (gray) lets you start in the bottom row.](figure:triangle_cells)

The right-hand side is $q_1 \cdot b = \tfrac{21}{5} + \tfrac{4}{5} = 5$ and $q_2 \cdot b = 4$. The bottom row says $2\,w_2 = 4$, so $w_2 = 2$. The top row says $5\,w_1 + 5 \cdot 2 = 5$, so $w_1 = -1$.

## The projection, with orthonormal columns

Put $A = QR$ into $P = A\,(A^\top A)^{-1} A^\top$ as well. Every $R$ meets its inverse, and what is left is

$$
P = Q\,Q^\top = q_1\,q_1^\top + q_2\,q_2^\top
$$

Read the right-hand side: the projection onto $q_1$ plus the projection onto $q_2$. One column at a time and add: with $a_1$ and $a_2$ this was wrong. With $q_1$ and $q_2$ it is right, and no division is needed, because both have the length 1.

## Task

Your $A$ and your $b$ are those of the last checkpoint:

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

1. Run Gram–Schmidt on the columns of $A$, the first column first. Write down $Q$ and $R$.
2. Find the right-hand side $Q^\top b$.
3. Solve $R\,w = Q^\top b$ for the amounts $w$ of the two patterns in the fitted patch.

## What to submit

- $Q$: three rows of two boxes, $q_1$ in the left column. $q_1$ points the same way as $a_1$, not the opposite way.
- $R$: two rows of two boxes. Type the 0 too. Both numbers on the diagonal are positive.
- $Q^\top b$: $q_1 \cdot b$ in the top box, $q_2 \cdot b$ in the bottom box. These are dot products with $q_1$ and $q_2$, not with $a_1$ and $a_2$.
- $w$: $w_1$ in the top box, $w_2$ in the bottom box.

The checkpoint passes when all four are right. A check before you send: $Q\,R$ must give your $A$ back.

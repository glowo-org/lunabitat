---
title: With orthonormal columns
kind: answer
fields: [Q, R, c, w]
label_Q: "The matrix $Q$ of $A = QR$ for $A = {{ two.A | tex }}$, by Gram–Schmidt with the first column first: three rows of two boxes"
label_R: "The triangular matrix $R$ of $A = QR$, with a positive diagonal: two rows of two boxes"
label_c: "The right-hand side $Q^\top b$ of $R\,w = Q^\top b$ for $b = {{ two.b | tex }}$: $q_1 \cdot b$ in the top box, $q_2 \cdot b$ in the bottom box"
label_w: "The amounts $w$ of the fit $A\,w \approx b$, from $R\,w = Q^\top b$: $w_1$ in the top box, $w_2$ in the bottom box"
---
The projection belongs to the plane, not to the two arrows that describe it. So describe the plane of your patterns with better arrows. [Gram–Schmidt](concept:gram-schmidt), from *Six Numbers, One Rotation*, turns $a_1$ and $a_2$ into $q_1$ and $q_2$ in the same plane, of length 1 and at a right angle.

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

![Your patterns and your patch, the same as in checkpoint 2.](figure:two_given)

## The factors $Q$ and $R$

Put $q_1$ and $q_2$ into the columns of a matrix $Q$. The triangular factor that goes with it was called $T$ in that problem, because $R$ was the rotation there. Everywhere else it is called $R$:

$$
A = QR \qquad R = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix}
$$

Here $u_2$ is what is left of $a_2$ without its part along $q_1$. Every $A$ with independent columns has such a **QR factorisation**.

With it, the amounts $w$ of the best mix $A\,w \approx b$ come from a system that is already triangular:

$$
R\,w = Q^\top b
$$

## What to submit

- $Q$: three rows of two boxes, $q_1$ in the left column. $q_1$ points the same way as $a_1$.
- $R$: two rows of two boxes, the 0 included. Both numbers on its diagonal are positive.
- $Q^\top b$: $q_1 \cdot b$ in the top box, $q_2 \cdot b$ in the bottom box.
- $w$: $w_1$ in the top box, $w_2$ in the bottom box.

## Note

A check before you send: $Q\,R$ must give your $A$ back.

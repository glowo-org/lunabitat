## At a right angle

$$
\lambda_1 = {{ lam1 }}: \quad q_1 = {{ q1_tex }} \qquad\qquad \lambda_2 = {{ lam2 }}: \quad q_2 = {{ q2_tex }}
$$

The opening said that the two directions stand at a right angle. Here it is in your numbers: $q_1 \cdot q_2 = 0$.

![The gradients of your window (gray), drawn from one point, and the two directions that $M$ only stretches: $q_1$ (blue) and $q_2$ (orange). They stand at a right angle.](figure:two_directions)

**Two eigenvectors of a symmetric matrix that belong to different eigenvalues are always perpendicular.** That holds for a symmetric matrix of any size.

Why? A matrix moves to the other side of a dot product by being transposed, as *Points as Rows* showed. A symmetric matrix is its own transpose, so $M$ moves over unchanged:

$$
(M q_1) \cdot q_2 = q_1 \cdot (M q_2)
$$

The left side is $\lambda_1\,(q_1 \cdot q_2)$, and the right side is $\lambda_2\,(q_1 \cdot q_2)$. The two eigenvalues differ, so both sides can only be equal when $q_1 \cdot q_2 = 0$.

So the second direction costs no work: turn the first one by a right angle, $(x, y) \to (-y, x)$. From $({{ v1 | join(', ') }})$ you get $({{ turned | join(', ') }})$, and that is your $q_2$, up to its length and its sign.

And a symmetric matrix always has its two directions. For $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ the eigenvalues are

$$
\lambda = \tfrac12\left(a + c \pm \sqrt{(a - c)^2 + 4b^2}\right)
$$

What stands under the root is never negative, so both are real numbers. Other matrices may have no such direction: a turn of the plane by 30° keeps none at all.

## The slip

The null space of $M - {{ lam1 }}\,I$ gives $({{ v1 | join(', ') }})$. That is an eigenvector, but its length is $\sqrt{ {{ n }} }$, not 1. The unit vector has the entries {{ q1_typed }}.

## Next

Two directions and two factors: that is all there is to know about $M$. In the next step you build $M$ again from these four things, and there the length 1 is needed.

## A right angle, and two layers

$$
\lambda_1 = {{ sh.t1 }}: \quad q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.t2 }}: \quad q_2 = {{ sh.q2 }}
$$

$M$ is symmetric, so its two directions stand at a right angle: $q_1 \cdot q_2 = 0$. The second one costs no work. Turn the first by a right angle, $(x, y) \to (-y, x)$, and you have it.

![The gradients of your three pixels (gray), drawn from one point, and the two directions that $M$ only stretches: $q_1$ (blue) and $q_2$ (orange).](figure:two_directions)

The layer of $q_1$ needs the unit vector twice, once as the column and once as the row. So the length $\sqrt{ {{ sh.size }} }$ is divided out twice, and no root is left:

$$
L_1 = \lambda_1\, q_1 q_1^\top = \frac{ {{ sh.t1 }} }{ {{ sh.size }} } {{ sh.outer | tex }} = {{ sh.L1 | tex }}
$$

What is left of $M$ is the layer of the other direction:

$$
M - L_1 = {{ sh.L2 | tex }} = \lambda_2\, q_2 q_2^\top
$$

A symmetric matrix is two stretches at right angles and nothing else.

For the tracker, the brightness of your patch changes most along $q_1$ and least along $q_2$. It can hold on to a patch only when the brightness changes in both directions, so it asks whether even the smaller eigenvalue, here ${{ sh.t2 }}$, is large enough.

The slip here is to build the layer from the eigenvector as it comes out of the null space, $v = ({{ sh.u1 | join(', ') }})$. Its length is $\sqrt{ {{ sh.size }} }$ and not 1, so every entry comes out ${{ sh.size }}$ times too large:

$$
\lambda_1\, v v^\top = {{ sh.slip | tex }}
$$

If this checkpoint was harder than it should be, the practice problem for it is *Two Stretches at Right Angles*.

## Next

Many frames later the patch looks different, so its structure tensor is a new matrix $N$. The tracker looks for the patch again, by trying shifts.

## Minus the trace, and the determinant

$$
\det \begin{bmatrix} {{ A[0][0] }} - \lambda & {{ A[0][1] }} \\ {{ A[1][0] }} & {{ A[1][1] }} - \lambda \end{bmatrix} = {{ sh.expand }} = {{ sh.poly }}
$$

So $p = {{ sh.p }}$ and $q = {{ sh.q }}$. Look at where they come from. The sum of the diagonal entries of a matrix is called its **trace**; for your $A$ it is ${{ sh.trace_sum }} = {{ sh.trace }}$, and $p$ is minus that. And $q$ is the determinant of $A$ itself. This holds for every 2x2 matrix:

$$
\det(A - \lambda I) = \lambda^2 - (\text{trace of } A)\,\lambda + \det A
$$

Your polynomial is 0 at two places:

$$
{{ sh.poly }} = {{ sh.factored }} = 0 \quad\Longrightarrow\quad \lambda_1 = {{ sh.l1 }}, \quad \lambda_2 = {{ sh.l2 }}
$$

![The determinant of $A - \lambda I$ as $\lambda$ moves along the axis. Only at the two green points is it 0: only there does $A - \lambda I$ press the plane flat.](figure:where_it_is_zero)

One of them, ${{ sh.lam }}$, is the factor of ${{ sh.kept }}$ from checkpoint 1. The other, ${{ sh.other }}$, belongs to a direction that you have not seen yet.

Two quick checks work for every pair of eigenvalues. Their sum is the trace, ${{ sh.sum }} = {{ sh.trace }}$. Their product is the determinant, ${{ sh.product }} = {{ sh.det }}$.

*Harris Corner Response* uses just these two numbers: it judges a patch by the trace and the determinant of a 2x2 matrix, and never solves for the eigenvalues.

## The diagonal is not the answer

It is tempting to read the eigenvalues off the diagonal: ${{ A[0][0] }}$ and ${{ A[1][1] }}$. Their sum is right, but their product ${{ sh.ad }}$ is not ${{ sh.det }}$: the product ${{ sh.bc }}$ of the other two entries is missing. Only when one of those two entries is 0 does the diagonal hold the eigenvalues.

## Next

You know by which factors $A$ stretches. You do not know yet along which directions.

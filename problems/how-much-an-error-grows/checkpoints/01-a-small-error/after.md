## The worst case

$$
X = A^{-1} b = {{ k1.X | tex }}, \qquad \delta X = A^{-1}\,\delta b = {{ k1.dX | tex }}
$$

The error is ${{ k1.rel_b }}$ of the readings, and the change is ${{ k1.rel_x }}$ of the point. Divide the second by the first: solving made the error **grow** by a factor of ${{ k1.kappa }}$. Now the condition number:

$$
A^\top A = {{ k1.G | tex }}, \qquad \sigma_1 = \sqrt{ {{ k1.l1 }} } = {{ k1.s1 }}, \quad \sigma_2 = \sqrt{ {{ k1.l2 }} } = {{ k1.s2 }}, \qquad \kappa(A) = {{ k1.kappa }}
$$

It is the same number. Your readings and your error were chosen as the worst case: with these cameras no error can grow more.

Here is why. Recall $A v_i = \sigma_i u_i$, and read it backwards: $A^{-1} u_i = v_i / \sigma_i$. So solving divides the part of the readings along $u_1$ by $\sigma_1$, and the part along $u_2$ by $\sigma_2$.

![Left: your exact readings $b$ and your error (red). The gray circle holds every error of the same length. Right: your point $X$ and its change (red). Solving sends the circle to the gray ellipse. The two arrows are drawn equally long, so you can compare: the ellipse is as wide as the circle along $X$, and ${{ k1.kappa }}$ times as wide across it. Your error went to its far end. Green: the point computed from the readings that came.](figure:error_ellipse)

Your $b$ lies along $u_1 = {{ k1.u1 }}$. Solving divides it by the large $\sigma_1 = {{ k1.s1 }}$, so $X$ is as short as readings of this length can make it. Your $\delta b$ lies along $u_2 = {{ k1.u2 }}$. Solving divides it by the small $\sigma_2 = {{ k1.s2 }}$ only, so $\delta X$ is as long as an error of this length can make it. A short point and a long change: nothing is worse. Turn the same error along $u_1$, and it does not grow at all: it is divided by $\sigma_1$, as your readings are. For all readings and all errors,

$$
\frac{\lVert \delta X \rVert}{\lVert X \rVert} \;\le\; \kappa(A)\,\frac{\lVert \delta b \rVert}{\lVert b \rVert}
$$

## $A^\top A$ squares it

$A^\top A$ is symmetric, and its eigenvalues ${{ k1.l1 }}$ and ${{ k1.l2 }}$ are positive, so they are its singular values as well. Their ratio is $\kappa(A^\top A) = \kappa(A)^2 = {{ k1.k2 }}$. That is why *A Fit That Must Not Square* kept away from the normal equations: at degree 10 its matrix has a condition number of about $2 \cdot 10^7$, and $A^\top A$ one of about $5 \cdot 10^{14}$.

## Not the determinant

"A determinant near 0 means a matrix that is nearly singular, so a bad one." It sounds right, and it is a slip. The determinant measures area. Let both cameras zoom out a hundred times: $A$ becomes $\frac{1}{100} A$, the size of its determinant falls from ${{ k1.det }}$ to ${{ k1.det_small }}$, and $\kappa$ is still ${{ k1.kappa }}$, because both singular values shrink together.

## Next

Your two cameras differ in their zoom and in where they look. Next the zooms are equal, and only the directions are left.

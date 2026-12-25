## The layers add up to $M$

$$
L_1 + L_2 = {{ L1_tex | tex }} + {{ L2_tex | tex }} = {{ M | tex }} = M
$$

Why? Let a layer act on a vector $w$, and move the brackets: $(q\,q^\top)\,w = q\,(q^\top w) = (q \cdot w)\,q$. For a unit vector $q$ this is the shadow of $w$ on the line of $q$, the projection of *Along the Line and Away from It*. So $L_1$ takes the shadow of $w$ on $q_1$ and stretches it by $\lambda_1$, and $L_2$ does the same on $q_2$ with $\lambda_2$.

![Left: $w = ({{ w | join(', ') }})$ and its shadows on $q_1$ (blue) and on $q_2$ (orange). Right: each shadow stretched by its eigenvalue, ${{ lam1 }}$ and ${{ lam2 }}$, and their sum $Mw = ({{ Mw | join(', ') }})$ (green). The two parts are not drawn to the same scale.](figure:split_and_stretch)

The two shadows add up to $w$, because $q_1$ and $q_2$ stand at a right angle. Each shadow is an eigenvector, so $M$ stretches it by its own factor. That makes $Mw = L_1 w + L_2 w$ for every $w$:

$$
M = \lambda_1\, q_1 q_1^\top + \lambda_2\, q_2 q_2^\top
$$

**Two stretches at right angles, and nothing else.** Put $q_1$ and $q_2$ into the columns of a matrix $Q$ and the eigenvalues on the diagonal of $\Lambda$, and the same sum is one product, $M = Q \Lambda Q^\top$. It is the $V \Lambda V^{-1}$ of *Again and Again* with an inverse that costs nothing: $Q$ is an [orthogonal matrix](concept:orthogonal-matrices), so $Q^{-1} = Q^\top$.

## The slip

With the whole eigenvector $v = ({{ v1 | join(', ') }})$ in the place of $q_1$, the layer comes out as $\lambda_1\, v v^\top = {{ slip1 | tex }}$: every entry is ${{ n }}$ times too large, because $v \cdot v = {{ n }}$. A layer needs the length 1.

## Next

A window of a video has a symmetric matrix with three rows. There the right angles do part of the work for you.

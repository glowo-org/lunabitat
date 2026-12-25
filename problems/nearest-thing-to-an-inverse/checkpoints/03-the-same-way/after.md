## Back where it can, zero elsewhere

Your $A$ has only one singular value that is not 0, so $A^+$ is a single step back:

$$
\sigma_1 = {{ k3.sigma }}, \qquad u_1 = {{ k3.u }}, \qquad v_1 = {{ k3.v }}
$$

$$
A^+ = \tfrac{1}{\sigma_1}\, v_1 u_1^\top = {{ k3.front }} {{ k3.vu | tex }} \qquad A^+ b = {{ k3.X | tex }} \qquad d = {{ k3.d | tex }}
$$

Follow your readings through $\tfrac{1}{\sigma_1}\, v_1\,(u_1^\top b)$. Two things happen to them.

**Only what the cameras can produce is kept.** Cameras that look the same way, with zooms in the ratio ${{ k3.ratio }}$, give every point three readings in that ratio: a multiple of $u_1$. So $u_1^\top b$ keeps the part of $b$ along $u_1$. The rest of your $b$ is noise, at a right angle to $u_1$, and it goes to 0. That is least squares. The dashed green line, ${{ k3.line }}$, holds all the least-squares points.

**The answer is a multiple of $v_1$.** $v_1$ points across the lines of sight. Along them, in the direction $d$, the cameras see nothing, and $A^+$ answers nothing: of all the points on the green line you get the one nearest to the origin.

![Your three lines (thin), the line of all the least-squares points (dashed), and $A^+ b$, the point of it nearest to the origin. $d$ points along the lines of sight. The red ring is the least-squares point with $y = 0$.](figure:shortest_of_the_best)

So one matrix does both: least squares where there are too many equations, and the shortest answer where there are too few. The red ring is the habit of elimination again: a least-squares point, $({{ k3.Z | join(',\\ ') }})$, but not the shortest.

## The slip

Neither formula of the earlier steps can be used here:

$$
A^\top A = {{ k3.G | tex }} \quad \text{has the determinant } 0
$$

and so has $A A^\top$. Put $A = U\,\Sigma\,V^\top$ into the first formula, and it becomes $V(\Sigma^\top \Sigma)^{-1}\Sigma^\top U^\top = V\,\Sigma^+ U^\top$: the same matrix, as long as $A^\top A$ has an inverse. The SVD does not need that, so it always works: `np.linalg.pinv` computes $V\,\Sigma^+ U^\top$.

A window of an optical-flow tracker on a straight edge has such an $A$: all its gradients point across the edge. $A^+ b$ is then the normal flow of *When the Data Cannot Decide*.

## Next

Cameras that look exactly the same way are rare. Cameras that look almost the same way are common, and they are harder to deal with.

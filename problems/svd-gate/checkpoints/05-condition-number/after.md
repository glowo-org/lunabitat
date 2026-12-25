## One more pixel, and noise moves the flow less

From checkpoint 4, $B^\top B$ has the eigenvalues ${{ k5.m1 }}$ and ${{ k5.m2 }}$. Their roots are the singular values of $B$:

$$
\kappa(B) = \sqrt{\frac{ {{ k5.m1 }} }{ {{ k5.m2 }} }}{{ k5.kB }}
$$

The fourth pixel, with the gradient $g$, adds $g\,g^\top$ to that matrix:

$$
B_4^\top B_4 = {{ k4.H | tex }} + {{ k5.outer | tex }} = {{ k5.G4 | tex }} \qquad {{ k5.poly }} = {{ k5.factored }}
$$

$$
\kappa(B_4) = \sqrt{\frac{ {{ k5.n1 }} }{ {{ k5.n2 }} }}{{ k5.k4 }}
$$

**The noise.** The least-squares flow of a window $M$ is $M^+ b$, so the noise changes it by $\delta f = M^+ \delta b$. The pseudo-inverse divides the part of $\delta b$ along each $u_i$ by $\sigma_i$. So $\delta f$ is longest when all of $\delta b$ lies along the $u_i$ that belongs to the smallest singular value, and then its length is $1 / \sigma_{\min}$: ${{ k5.worst[0] }}$ pixels for $B$, and ${{ k5.worst[1] }}$ for $B_4$.

![All the flows that a noise of length 1 can add to the answer of the window: left with three pixels, right with four, at one scale. Orange: the direction that the window reads weakest. Blue: the direction that it reads strongest.](figure:noise_reach)

The new pixel reads the flow $d$ of checkpoint 4 well: $(g \cdot d)^2 = {{ k5.sees }}{{ k5.sees_dec }}$, where the squares of the three old readings add up to only ${{ k5.m2 }}$. {% if k5.same_weakest %}Along $d$ the squares of the readings now add up to ${{ k5.along }}$. That is the new smallest eigenvalue: $d$ is still the flow that is read weakest, but it is no longer left to the noise.{% else %}Along $d$ the squares of the readings now add up to {% if not k5.along_exact %}about {% endif %}${{ k5.along }}$. Another flow is now the one that is read weakest, but even for that one they add up to ${{ k5.n2 }}$, the new smallest eigenvalue.{% endif %}

**What $\kappa$ compares.** Let $b = M f$ be the exact readings of a flow $f$, without noise. They are at most $\sigma_{\max} \lVert f \rVert$ long, and the noise $\delta b$ changes the flow by at most $\lVert \delta b \rVert / \sigma_{\min}$. Together:

$$
\frac{\lVert \delta f \rVert}{\lVert f \rVert} \le \kappa\,\frac{\lVert \delta b \rVert}{\lVert b \rVert}
$$

In the worst case, an error of one percent in the readings becomes $\kappa$ percent in the flow. Your first window, at a corner, has $\kappa(A) = \sqrt{ {{ k5.a1 }} / {{ k5.a2 }} }{{ k5.kA }}$.

The slip here is to take the eigenvalues of $B^\top B$ for the singular values. Their ratio, ${{ k5.m1 }} / {{ k5.m2 }}{% if k5.squared %} = {{ k5.squared }}{% endif %}{{ k5.squared_dec }}$, is $\kappa(B)^2$. It is a condition number too: that of $B^\top B$, the matrix of the normal equations.

If this checkpoint was harder than it should be, the practice problem for it is *How Much an Error Grows*.

## The block is done

With this gate accepted, the block *The singular value decomposition* is behind you.

The block *Covariance and principal components*, in the probability track, goes on from here, and it starts with *The Shape of a Cloud*. Look once more at the tips of the three gradients of your first window, as a cloud of points in the plane. $A^\top A$ says how far that cloud spreads in each direction: most along $v_1$, where the squares add up to $\sigma_1^2$, and least along $v_2$. That block asks the same of any cloud of points. It measures from the mean of the cloud, and it takes the mean of the squares, not their sum.

## Every layer you drop adds its $\sigma^2$

The pixel first. In row {{ stack.at[0] }} and column {{ stack.at[1] }}, the pattern $u_1 v_1^\top$ has the entry $\tfrac12 \cdot \tfrac12$, and $u_2 v_2^\top$ has $\left({{ "-" if three.u2 < 0 else "" }}\tfrac12\right) \cdot \left({{ "-" if three.v2 < 0 else "" }}\tfrac12\right)$:

$$
\tfrac14 \cdot {{ stack.sigma[0] }} {{ three.sign2 }} \tfrac14 \cdot {{ stack.sigma[1] }} = {{ three.pixel }}
$$

Your patch has ${{ three.whole }}$ at that place: the two weak layers make up the difference.

![Your four layers, the strongest first, all in one scale: middle grey is 0, a lighter cell is positive, a darker cell is negative. The further a cell is from 0, the lighter or darker it is.](figure:four_layers)

Now the distances. A pattern $u_i v_i^\top$ is a table of sixteen entries, each $\tfrac14$ or $-\tfrac14$, so its length is 1. Two different patterns stand at a right angle: multiply them pixel by pixel and add, and the sum is $(u_i \cdot u_j)(v_i \cdot v_j) = 0$.

So the four patterns are an orthonormal basis, like the four patterns of *The Transpose Leads Back*. There the four patterns were the same for every patch. Here they belong to your patch: another patch has other $u_i$ and $v_i$. The singular values are the coordinates of your patch in this basis. What you drop has the coordinates $\sigma_{k+1}, \dots, \sigma_4$, and Pythagoras gives its length:

$$
\lVert A - A_k \rVert_F = \sqrt{\sigma_{k+1}^2 + \dots + \sigma_4^2}
$$

$$
\begin{aligned} \lVert A - A_1 \rVert_F &= \sqrt{ {{ stack.sigma[1] }}^2 + {{ stack.sigma[2] }}^2 + {{ stack.sigma[3] }}^2 } = {{ three.errs[0] }}{% if three.rooted[0] %} \approx {{ three.decimals[0] }}{% endif %} \\ \lVert A - A_2 \rVert_F &= \sqrt{ {{ stack.sigma[2] }}^2 + {{ stack.sigma[3] }}^2 } = {{ three.errs[1] }}{% if three.rooted[1] %} \approx {{ three.decimals[1] }}{% endif %} \\ \lVert A - A_3 \rVert_F &= {{ three.errs[2] }} \end{aligned}
$$

The slip is to add the singular values themselves, ${{ stack.sigma[1] }} + {{ stack.sigma[2] }} + {{ stack.sigma[3] }} = {{ three.added }}$ for the first distance. Lengths at right angles add by their squares.

![The pictures of one, two and three layers, and your patch.](figure:closer_and_closer)

So how many layers are enough? Measured as in the step before, one layer keeps about ${{ three.keeps1 }}\%$ of your patch, and two keep about ${{ three.keeps2 }}\%$.

$A_k$ has rank $k$, and no matrix of rank $k$ is closer to $A$. It is called the **low-rank approximation** of $A$.

A patch this small does not get cheaper: a layer costs $4 + 4 = 8$ numbers, so two layers cost as much as the 16 pixels. For a patch of 64 by 64, ten layers cost 1280 numbers, not 4096.

## Next

The kernel of a filter, its table of weights, can be cut down in the same way. In the last step you keep a single layer of a kernel.

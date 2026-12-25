## Every gradient moved onto one line

The nearest matrix of rank 1 is the first layer of the singular value decomposition, $A_1 = \sigma_1\,u_1 v_1^\top$. Since $\sigma_1 u_1$ is $A\,v_1$, it is a column times a row:

$$
A_1 = (A\,v_1)\,v_1^\top = \frac{1}{ {{ k2.n }} } {{ k2.Aw | tex }} {{ k2.w1_row | tex }} = {{ k2.A1 | tex }}
$$

![Your three gradients from one point, each with the number of its pixel. A blue dot is the shadow of a gradient on the line of $v_1$. The orange line stands at a right angle to it.](figure:read_best)

Row $i$ of $A_1$ is a blue dot: the shadow of gradient $i$ on the line of $v_1$. So $A_1$ is a window on an edge, with all its gradients along $v_1$.

**Why this line?** Moving the gradients onto a line loses the dashed pieces. By Pythagoras, the squared length of a gradient is that of its shadow plus that of its dashed piece. So the line that loses least is the one that keeps most. Along $v_1$ the squares of the three shadows add up to $\sigma_1^2 = {{ k1.l1 }}$, and along no other line do they add up to more.

![Your window is the edge nearest to it plus what is left: a second edge, across the first.](figure:layers)

What is left is the second layer:

$$
A - A_1 = {{ k2.rest | tex }} = \sigma_2\,u_2 v_2^\top
$$

Its six squares add up to ${{ k2.rest_sum }}$, which is $\sigma_2^2$. **The distance is the singular value that you drop:** $\lVert A - A_1 \rVert_F = \sigma_2 = {{ k1.s2 }}$.

The six squares of $A$ itself add up to $\sigma_1^2 + \sigma_2^2 = {{ k2.total }}$. So the edge keeps

$$
\frac{\lVert A_1 \rVert_F^2}{\lVert A \rVert_F^2} = \frac{\sigma_1^2}{\sigma_1^2 + \sigma_2^2} = \frac{ {{ k1.l1 }} }{ {{ k2.total }} }{% if k2.kept_reduced %} = {{ k2.kept }}{% endif %}
$$

of your window, {% if not k2.percent_exact %}about {% endif %}${{ k2.percent }}\%$. A window that is nearly an edge keeps nearly all of itself.

The slip here is to make $A\,v_1$ a unit vector and to leave it so. That vector is $u_1$, and $u_1 v_1^\top$ is an edge in the right direction, but with the strength 1 where yours has $\sigma_1 = {{ k1.s1 }}$: every entry comes out $\sigma_1$ times too small. The length of $A\,v_1$ belongs to the layer.

If this checkpoint was harder than it should be, the practice problem for it is *A Few Layers Are Enough*.

## Next

A frame arrives, and the window has to say how it moved.

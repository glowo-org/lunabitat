## What the first layer leaves

Your patch has two rows, so $A A^\top$ is the small matrix to work with. Its eigenvalues are $\sigma_1^2$ and $\sigma_2^2$:

$$
A A^\top = {{ two.G | tex }}, \qquad \lambda^2 - {{ two.tr }}\,\lambda + {{ two.det }} = 0, \qquad \sigma_1^2 = {{ two.lam1 }}, \quad \sigma_2^2 = {{ two.lam2 }}
$$

The eigenvector of ${{ two.lam1 }}$ is $({{ two.x }}, {{ two.y }})$, so $u_1 = ({{ two.x }}, {{ two.y }}) / \sqrt{ {{ two.n }} }$. You can do without $v_1$: since $A^\top u_1 = \sigma_1 v_1$, the row $\sigma_1 v_1^\top$ is $u_1^\top A$. So the layer is a column times a row:

$$
A_1 = u_1\,(u_1^\top A) = \frac{1}{ {{ two.n }} } \begin{bmatrix} {{ two.x }} \\ {{ two.y }} \end{bmatrix} \begin{bmatrix} {{ two.row | join(' & ') }} \end{bmatrix} = {{ two.A1 | tex }}
$$

![Your first layer, plus what it leaves, is your patch. In the middle table a light cell is positive, a darker cell is negative, and a cell in between is 0.](figure:layer_and_rest)

What it leaves is the second layer, $A - A_1 = \sigma_2\,u_2 v_2^\top$. Square its six entries and add them: the sum is ${{ two.lam2 }}$, which is $\sigma_2^2$.

**The distance is the singular value that you drop**, so its square is:

$$
\lVert A - A_1 \rVert_F^2 = \sigma_2^2 = {{ two.lam2 }}
$$

In the same way $\lVert A_1 \rVert_F^2 = \sigma_1^2$, and the six squared pixels of your patch add up to $\sigma_1^2 + \sigma_2^2 = {{ two.total }}$. So the first layer keeps $\frac{ {{ two.lam1 }} }{ {{ two.total }} }{% if two.kept_reduced %} = {{ two.kept }}{% endif %}$ of the patch, about ${{ two.percent }}\%$.

## Why no other layer comes closer

![The columns $a_1$, $a_2$, $a_3$ of your patch as points: the top pixel to the right, the bottom pixel upwards. Their shadows (purple) on the line of $u_1$ (blue) are the columns of $A_1$. A green piece is what is left of a column.](figure:columns_on_a_line)

Look at the three columns of your patch as points of the plane. In a patch of one layer every column is a multiple of one column, so its points lie on one line through the origin.

Choose such a line, with the unit vector $x$. The point of the line nearest to a column $a_j$ is its shadow, as in *Along the Line and Away from It*, and by Pythagoras the squared miss is $\lVert a_j \rVert^2 - (x \cdot a_j)^2$. Add the three columns:

$$
\text{squared distance} = \lVert A \rVert_F^2 - \lVert A^\top x \rVert^2
$$

So the best line is the one whose unit vector $A^\top$ stretches the most. No unit vector is stretched by more than $\sigma_1$ ($A^\top$ has the same singular values as $A$), and $u_1$ is stretched by exactly that. The squared distance cannot go below $\lVert A \rVert_F^2 - \sigma_1^2 = \sigma_2^2$, and the first layer reaches it. This is the theorem of Eckart and Young.

## The slip

The slip is to build the layer as in the step before, from a row and a column of the patch itself: say the strongest ones, row {{ two.slip_row }} and column {{ two.slip_col }}, divided by the pixel where they cross. That is a layer, but not the closest one. Its squared distance to your patch is ${{ two.slip_err }}${% if not two.slip_whole %}, about ${{ two.slip_err_dec }}${% endif %}, not ${{ two.lam2 }}$.

## Next

A patch with more rows has more layers, and then you can keep more than one.

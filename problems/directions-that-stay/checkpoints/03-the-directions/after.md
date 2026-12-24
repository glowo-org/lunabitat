## One equation is left

Subtract $\lambda_1 = {{ sh.l1 }}$ from both diagonal entries of $A$:

$$
A - \lambda_1 I = {{ sh.M1 | tex }}
$$

The determinant of this matrix is 0, so its second row is a multiple of its first. Both rows say the same thing:

$$
{{ sh.eq1 }} = 0
$$

One equation for two unknowns leaves a line of solutions. Take any of them except $(0, 0)$:

$$
v_1 = {{ sh.v1 | tex }}
$$

In the same way, for $\lambda_2 = {{ sh.l2 }}$:

$$
A - \lambda_2 I = {{ sh.M2 | tex }} \qquad { {{ sh.eq2 }} } = 0 \qquad v_2 = {{ sh.v2 | tex }}
$$

Check them with a product, as in checkpoint 1: $Av_1 = ({{ sh.Av1 | join(', ') }})$, which is ${{ sh.l1 }}\,v_1$, and $Av_2 = ({{ sh.Av2 | join(', ') }})$, which is ${{ sh.l2 }}\,v_2$. And $v_{{ sh.which }}$ lies on the line of your arrow ${{ sh.kept }}$ from checkpoint 1, as it must.

## The row is the question, not the answer

The row $({{ sh.row | join(', ') }})$ of $A - \lambda_1 I$ holds the two coefficients of the equation. The eigenvector is what solves that equation, and it stands at a right angle to the row. The row itself is no eigenvector: $A$ sends it to $({{ sh.row_image | join(', ') }})$, which is no multiple of it.

## Your warp on its own grid

![The paper is now ruled along $v_1$ and $v_2$ (faint). Dashed: one cell before the warp. Purple: the same cell after it, with $Av_1$ and $Av_2$ along two of its sides.](figure:on_its_own_grid)

On squared paper the warp pulled the letter out of shape, in a way that is hard to put into words. On paper ruled along $v_1$ and $v_2$ it is two stretches: by ${{ sh.l1 }}$ along $v_1${% if sh.l1_negative %}, where the minus sign flips the cell to the other side,{% endif %} and by ${{ sh.l2 }}$ along $v_2$. In the basis $(v_1, v_2)$ the matrix of the warp is

$$
D = \begin{bmatrix} {{ sh.l1 }} & 0 \\ 0 & {{ sh.l2 }} \end{bmatrix}
$$

This is the kind of simple matrix you met in *Same Map, Other Axes*. There the basis was given; now you can find it.

## Next

A map of the plane can have two directions that stay. The next map acts on space: the turn of a camera.

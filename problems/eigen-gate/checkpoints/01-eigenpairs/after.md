## Two lines that stay

The eigenvalues are the numbers $\lambda$ for which $W - \lambda I$ sends some arrow other than 0 to zero, so its determinant is 0:

$$
\det {{ sh.Wl | tex }} = {{ sh.poly }} = {{ sh.factored }}
$$

So $\lambda_1 = {{ sh.l1 }}$ and $\lambda_2 = {{ sh.l2 }}$. Each has a line of eigenvectors, the null space of $W - \lambda I$:

$$
W - \lambda_1 I = {{ sh.B1 | tex }}: \qquad { {{ sh.eq1 }} } = 0, \qquad v_1 = {{ sh.v1 | tex }}
$$

$$
W - \lambda_2 I = {{ sh.B2 | tex }}: \qquad { {{ sh.eq2 }} } = 0, \qquad v_2 = {{ sh.v2 | tex }}
$$

![The two lines that $W$ keeps. The faint, thick arrows are $v_1$ and $v_2$ before the warp. {% if sh.l2 == 1 %}$Wv_1$ lies on the line of $v_1$, and $W$ leaves $v_2$ as it is.{% else %}$Wv_1$ and $Wv_2$ lie on the same lines.{% endif %}](figure:two_lines)

For the tracker this means: an edge of the picture that runs along $v_1$ still runs along $v_1$ in the next frame, and is ${{ sh.l1 }}$ times as long. An edge along $v_2$ stays on its line too{% if sh.l2 == 1 %}, and keeps its length{% elif sh.l2 == -1 %}. It keeps its length, but it points the opposite way{% elif sh.l2 < 0 %}. It is ${{ -sh.l2 }}$ times as long and points the opposite way{% else %}, and is ${{ sh.l2 }}$ times as long{% endif %}. Every other edge is turned.

The slip here is to give a row of $W - \lambda I$ as the eigenvector. The row $({{ sh.row | join(', ') }})$ of $W - \lambda_1 I$ only holds the two coefficients of the equation. The eigenvector is what solves the equation, and it stands at a right angle to that row. $W$ sends the row itself to $({{ sh.row_image | join(', ') }})$, which is no multiple of it.

If this checkpoint was harder than it should be, the practice problem for it is *Directions That Stay*.

## Next

Another warp with the same two lines, frame after frame.

## The inverse is gone

With orthonormal columns there is nothing to invert: one triangular system gives the fit.

$$
Q = {{ k3.Q | tex }} \qquad R = {{ k3.R | tex }} \qquad Q^\top b = {{ k3.c | tex }}
$$

The bottom row of $R\,w = Q^\top b$ says ${{ k3.row2 }}${% if k3.r22 != 1 %}, so $w_2 = {{ k3.w2 }}${% endif %}. The top row says ${{ k3.row1 }}$, so $w_1 = {{ k3.w1 }}$. This mix of your patterns, ${{ k3.mix }}$, is $({{ k2.p | join(',\\ ') }})$: the fitted patch $p$ of checkpoint 2.

Why is it the same fit? Put $A = QR$ into the normal equations. The [transpose](concept:matrix-transpose) of $QR$ is $R^\top Q^\top$, and the columns of $Q$ are orthonormal, so $Q^\top Q = I$:

$$
R^\top Q^\top Q\,R\,w = R^\top Q^\top b \quad\Longrightarrow\quad R^\top R\,w = R^\top Q^\top b
$$

$R^\top$ has an inverse, because no number on its diagonal is 0. Multiply both sides by that inverse, and $R\,w = Q^\top b$ is left.

## One patch, two descriptions

![The plane of your patterns, laid flat, with $q_1$ to the right and $q_2$ up. The fitted patch $p$ (green) ends at the point $Q^\top b$. The dashed arrows walk $w_1$ times $a_1$, then $w_2$ times $a_2$, and end there too.](figure:frame_paper)

$Q^\top b$ holds the coordinates of $p$ in the frame $q_1$, $q_2$. The amounts $w$ describe the same $p$ as a mix of $a_1$ and $a_2$. The slip is to take the one for the other; $R$ leads from $w$ to $Q^\top b$.

In the frame you may project onto one column at a time and add, because the columns are at a right angle. Their length is 1, so there is no division either:

$$
P = q_1\,q_1^\top + q_2\,q_2^\top = Q\,Q^\top
$$

## In code

Code prefers this way to the normal equations. A computer rounds, and when two columns are nearly parallel, $A^\top A$ can lose the small difference between them. *A Fit That Must Not Square* shows it. `np.linalg.qr(A)` may return negative numbers on the diagonal of $R$, with the signs changed in the matching columns of $Q$. The product $QR$ is the same, and so is $w$.

## Next

$P$ has one more thing to say: how much each measurement counts. The last checkpoint reads it for a line through edge points.

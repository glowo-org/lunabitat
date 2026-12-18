## Your factors

Gram–Schmidt on your two columns, move by move:

- $\lVert a_1 \rVert^2 = {{ k3.sq1 }} = {{ k3.n1 }}$, so $\lVert a_1 \rVert = {{ k3.r11 }}$ and $q_1 = \left({{ k3.q1 | join(',\\ ') }}\right)$;
- $q_1 \cdot a_2 = {{ k3.dots }} = {{ k3.r12 }}$, so $u_2 = a_2 {{ k3.less }} = \left({{ k3.u2 | join(',\\ ') }}\right)$;
- $\lVert u_2 \rVert^2 = {{ k3.sq2 }} = {{ k3.n2 }}$, so $\lVert u_2 \rVert = {{ k3.r22 }}$ and $q_2 = \left({{ k3.q2 | join(',\\ ') }}\right)$.

$$
Q = {{ k3.Q | tex }} \qquad R = {{ k3.R | tex }}
$$

The right-hand side takes two dot products:

$$
Q^\top b = \begin{bmatrix} q_1 \cdot b \\ q_2 \cdot b \end{bmatrix} = {{ k3.c | tex }}
$$

Now solve $R\,w = Q^\top b$ from the bottom. The bottom row says ${{ k3.row2 }}${% if k3.r22 != 1 %}, so $w_2 = {{ k3.w2 }}${% endif %}. The top row says ${{ k3.row1 }}$, so $w_1 = {{ k3.w1 }}$.

The nearest mix of your patterns is ${{ k3.mix }}$, and that is $({{ k2.p | join(',\\ ') }})$: the fitted patch $p$ of the last checkpoint. No $A^\top A$ was formed, and no matrix was inverted.

## Two descriptions of one patch

The fitted patch $p$ lies in the plane of your patterns. Lay that plane flat on the page, with $q_1$ to the right and $q_2$ up:

![The plane of your patterns, laid flat. $a_1$ and $a_2$ end where the columns of $R$ say. The fitted patch $p$ (green) ends at the point $Q^\top b$. The thin arrows walk $w_1$ times $a_1$ and then $w_2$ times $a_2$: they end at $p$ too.](figure:frame_paper)

In this picture $p$ has two descriptions.

- In the frame $q_1$, $q_2$ its coordinates are $Q^\top b = ({{ k3.c | join(',\\ ') }})$. They cost two dot products.
- As a mix of your patterns its amounts are $w = ({{ k3.w | join(',\\ ') }})$. They are what the fit was asked for.

$R$ leads from one description to the other: its columns are $a_1$ and $a_2$ in the frame, so $R\,w$ is the mix $w$ written in the frame. That is the equation $R\,w = Q^\top b$. It is a change of coordinates, as in *A Grid of Your Own*. Typing $Q^\top b$ where $w$ is asked mixes the two descriptions up.

<!-- page -->

## The projection again

With your $Q$, the projection is two projections of the kind of checkpoint 1, added up:

$$
Q\,Q^\top = q_1\,q_1^\top + q_2\,q_2^\top = \frac{1}{ {{ k3.den2 }} }{{ k3.outer1 | tex }} + \frac{1}{ {{ k3.den2 }} }{{ k3.outer2 | tex }} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}
$$

It is the $P$ of the last checkpoint, found without an inverse.

The frame also gives the size of the leftover before any fit is made. $b$ is $p$ plus $e$, the two stand at a right angle, and $p$ is as long as its coordinates $Q^\top b$ say. By Pythagoras

$$
\lVert e \rVert^2 = \lVert b \rVert^2 - \lVert Q^\top b \rVert^2 = {{ k3.bb }} - {{ k3.cc }} = {{ k3.ee }}
$$

Check it with your leftover $e = ({{ k2.e | join(',\\ ') }})$: its squared length is ${{ k3.ee_work }} = {{ k3.ee }}$.

## Why code solves it this way

With whole numbers, both ways give the same $w$. A computer rounds every number, and then the two ways differ. To form $A^\top A$ is to multiply the columns with each other. If the columns are nearly parallel, the small differences between them fall below the rounding, and they are lost before the solving begins. $R\,w = Q^\top b$ never forms that product. Library solvers use QR or the SVD, never $A^\top A$: `np.linalg.lstsq` uses the SVD.

You cannot feel this by hand, where nothing is rounded. *A Fit That Must Not Square* shows it in code.

One thing to know when you call `np.linalg.qr(A)`: it may return $-q_1$ where you have $q_1$, with a negative number on the diagonal of $R$. The product $QR$ is the same, and so is $w$.

## Next

So far every measurement had the same weight in $P$. The last checkpoint goes back to a line through edge points, and looks at $P$ one point at a time.

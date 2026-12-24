## $T$ is $A$, seen from the frame

The three numbers that the moves met on the way are the entries of $T$:

$$
T = \begin{bmatrix} \lVert a_1 \rVert & q_1 \cdot a_2 \\ 0 & \lVert u_2 \rVert \end{bmatrix} = {{ k3.T | tex }}
$$

![The plane of $a_1$ and $a_2$, laid flat on the page and ruled along $q_1$ and $q_2$. The numbers along the edges count lengths of $q_1$ and of $q_2$.](figure:frame_paper)

Read where your arrows end: $a_1$ at $({{ k3.T[0][0] }}, 0)$ and $a_2$ at $({{ k3.T[0][1] }}, {{ k3.T[1][1] }})$. Those are the columns of $T$. So **$T$ holds the coordinates of the arrows in the frame**. In an orthonormal basis, coordinates are dot products with the basis vectors, and that gives $T$ in one product:

$$
T = Q^\top A
$$

The 0 in the corner says that $a_1$ needs no $q_2$: $q_1$ was made from $a_1$ alone. A matrix with only zeros below its diagonal is called **upper triangular**. Textbooks write $A = QR$ and call it the **QR factorisation**. Here $R$ is already the rotation, so the triangular factor is $T$.

The common slip is to put the length of $a_2$ on the diagonal. The entry is ${{ k3.T[1][1] }}$, the length of what was left of $a_2$: the dashed line in the picture. The arrow $a_2$ itself is longer.

## The coordinates of $b$

The long way is two dot products, $q_1 \cdot b$ and $q_2 \cdot b$. The short way uses $T$. $b = {{ k3.recipe }}$ is $A$ times the vector $x = ({{ k3.x | join(', ') }})$, so $b = Ax = Q\,(Tx)$, and

$$
y = Tx = \begin{bmatrix} {{ k3.y_work[0] }} \\ {{ k3.y_work[1] }} \end{bmatrix} = {{ k3.y | tex }}
$$

That is where $b$ ends in the picture.

## Next

Two vectors gave two columns of $Q$ and two columns of $T$. Next comes a third vector.

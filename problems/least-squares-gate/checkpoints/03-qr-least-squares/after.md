## What the result shows

The columns of $Q$ are orthonormal, so $Q^\top Q = I$. Put $A = Q\,R$ into the normal equations, and they shrink to $R\,f = Q^\top b$. The fitted part is $p = A\,f = Q\,(R\,f)$, so the amounts of $q_1$ and $q_2$ in it are $c = R\,f = Q^\top b$. Two dot products give them:

$$
c = Q^\top b = \begin{bmatrix} q_1 \cdot b \\ q_2 \cdot b \end{bmatrix} = \begin{bmatrix} {{ k3.c1_work }} \\[0.35em] {{ k3.c2_work }} \end{bmatrix} = {{ k3.c | tex }}
$$

![Frame 3 as two systems with the same solution. Left: the normal equations, which need an elimination. Right: $R\,f = c$, whose 0 (gray) lets you start in the bottom row.](figure:third_systems)

Solve $R\,f = c$ from the bottom. The bottom row says ${{ k3.row2 }}$, so $v = {{ k3.v }}$. The top row says ${{ k3.row1 }}$, so $u = {{ k3.u }}$:

$$
f = {{ k3.flow | tex }}
$$

No $A^\top A$ was formed, and nothing was eliminated.

## The leftover, without the fit

![Your $b$ of frame 3 (black), its fitted part $p$ in the plane of the columns (green) and the leftover $e$ (purple). The three form a triangle with a right angle at the tip of $p$.](figure:third_split)

Look at the triangle in the picture. $b$ is the fitted part $p$ plus the leftover $e$, and the two stand at a right angle. The fitted part is $p = Q\,c$, and $Q$ keeps lengths, so $p$ is as long as $c$. By Pythagoras:

$$
\lVert e \rVert^2 = \lVert b \rVert^2 - \lVert c \rVert^2 = ({{ k3.bb_work }}) - ({{ k3.cc_work }}) = {{ k3.bb }} - {{ k3.cc }} = {{ k3.left }}
$$

Check it the long way. The leftovers of your flow are $b - A\,f = {{ k3.e_pair }}$, and their squares add up to ${{ k3.e_work }} = {{ k3.left }}$. So the tracker knows how well a frame fits as soon as it has $c$, before it solves for the flow.

With whole numbers, the normal equations give the same flow. A computer rounds every number, and then the two ways differ: forming $A^\top A$ loses digits when the columns of $A$ are nearly parallel, and $R\,f = Q^\top b$ never forms it.

If this checkpoint was harder than it should be, the practice problem for it is *What a Fit Can Reach*, whose third checkpoint builds $Q$ and $R$. *A Fit That Must Not Square* shows in code what goes wrong without them.

## Next

So far every pixel counted the same, and the fit looked at one frame alone. A real tracker changes both.

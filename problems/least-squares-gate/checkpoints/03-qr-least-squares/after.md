## Two dot products, and the rest is short

The columns of $Q$ are orthonormal, so each amount is one dot product:

$$
c = Q^\top b = \begin{bmatrix} q_1 \cdot b \\ q_2 \cdot b \end{bmatrix} = \begin{bmatrix} {{ k3.c1_work }} \\[0.35em] {{ k3.c2_work }} \end{bmatrix} = {{ k3.c | tex }}
$$

**The flow.** With $A = Q\,R$, the normal equations shrink to $R\,f = c$. The bottom row says ${{ k3.row2 }}$, so $v = {{ k3.v }}$. The top row says ${{ k3.row1 }}$, so $u = {{ k3.u }}$.

**The leftovers.** You do not need them one by one, nor the flow. Look at the triangle:

![Your $b$ of frame 3 (black), its fitted part $p$ in the plane of the columns (green) and the leftover $e$ (purple). The triangle has a right angle at the tip of $p$.](figure:third_split)

$Q$ keeps lengths, so $p = Q\,c$ is as long as $c$. By Pythagoras:

$$
\lVert e \rVert^2 = \lVert b \rVert^2 - \lVert c \rVert^2 = ({{ k3.bb_work }}) - ({{ k3.cc_work }}) = {{ k3.bb }} - {{ k3.cc }} = {{ k3.left }}
$$

The slip here is to take $c$ for the flow. Both describe the same $p$, but $c$ holds the amounts of $q_1$ and $q_2$, and $f$ holds the amounts of the columns of $A$.

If this checkpoint was harder than it should be, the practice problem for it is *What a Fit Can Reach*, whose third checkpoint builds $Q$ and $R$. *A Fit That Must Not Square* shows in code what goes wrong without them.

## Next

So far every pixel counted the same, and the fit looked at one frame alone. A real tracker changes both.

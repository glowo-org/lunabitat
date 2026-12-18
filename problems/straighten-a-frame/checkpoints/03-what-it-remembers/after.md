## The two recipes

Read backwards, the moves say

$$
a_1 = {{ k2.t11 }}\,q_1 \qquad a_2 = {{ k3.a2_recipe }}
$$

and the two recipes are the columns of $T$:

![$A = QT$ with your numbers.](figure:factor_found)

The zero in the corner says that $a_1$ needs no $q_2$: $q_1$ was made from $a_1$ alone. A matrix with zeros below its diagonal is called **upper triangular**.

Look at where the three numbers went. The diagonal holds the two lengths, $\lVert a_1 \rVert$ and $\lVert u_2 \rVert$: the length of each arrow at the moment it was cut to 1. They are positive. Above the diagonal stands the dot product $q_1 \cdot a_2$ of move 2.

Textbooks call this the **QR factorisation** and write $A = QR$. In this problem $R$ is already the rotation, so the triangular factor is $T$ here. `np.linalg.qr(A)` gives you both factors. It may give a column of $Q$ with the other sign, and then the same row of $T$ has the other sign too; with a positive diagonal, as Gram–Schmidt makes it, there is only one such pair.

## $T$ is $A$, seen from the frame

![The plane of $a_1$ and $a_2$, laid on the page and ruled along $q_1$ and $q_2$. The numbers along the edges count lengths of $q_1$ and of $q_2$. $a_1$ lies on the first axis. The dashed line drops from the tip of $a_2$ at a right angle onto that axis.](figure:frame_paper)

This is the plane of your two arrows, laid flat on the page. The paper is ruled along $q_1$ and $q_2$. Read where the arrows end: $a_1$ at $({{ k3.T[0][0] }}, 0)$ and $a_2$ at $({{ k3.T[0][1] }}, {{ k3.T[1][1] }})$. Those are the columns of $T$.

So $T$ holds the coordinates of $a_1$ and $a_2$ in the frame. In *The Transpose Leads Back*, coordinates in an orthonormal basis were dot products with the basis vectors, and that gives a second way to write the factor: $T = Q^\top A$.

The frame is orthonormal, so this picture shows true lengths and true angles. It is your $A$ with nothing lost but the way the plane is turned in space, and that is what $Q$ keeps.

## The coordinates of $b$

**The short way.** $b = {{ k3.recipe }}$ is $A$ times the vector $x = ({{ k3.x | join(', ') }})$. Put $QT$ in place of $A$:

$$
b = Ax = Q\,(Tx)
$$

So the coordinates of $b$ in the frame are $y = Tx$:

$$
y = \begin{bmatrix} {{ k3.y_work[0] }} \\ {{ k3.y_work[1] }} \end{bmatrix} = {{ k3.y | tex }}
$$

**The long way.** Take the dot products of $b$ with the frame: $q_1 \cdot b = {{ k3.dots_b[0] }} = {{ k3.y[0] }}$ and $q_2 \cdot b = {{ k3.dots_b[1] }} = {{ k3.y[1] }}$. The same two numbers.

In the picture above, $b$ ends at $({{ k3.y[0] }}, {{ k3.y[1] }})$.

$x$ and $y$ describe one vector in two bases: $x$ counts in $a_1$ and $a_2$, and $y$ counts in $q_1$ and $q_2$. $T$ turns the first pair of numbers into the second. It is a change of basis, as in *Same Map, Other Axes*.

## Three slips

- **Rows and columns exchanged.** The matrix ${{ k3.transposed | tex }}$ has its zero in the other corner. Its first column would say that $a_1$ needs $q_2$.
- **$a_1$ in place of $q_1$.** The entry above the diagonal is $q_1 \cdot a_2 = {{ k2.t12 }}$, not $a_1 \cdot a_2$.
- **The length of $a_2$ on the diagonal.** The second diagonal entry is the length of what was left of $a_2$, which is ${{ k2.t22 }}$. $a_2$ itself is longer.

## Next

Two vectors gave two columns of $Q$ and a factor $T$ with two columns. Next comes a third vector.

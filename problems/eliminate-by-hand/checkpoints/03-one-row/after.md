## The first row of the map

$$
z = {{ show.zx | tex }} \qquad \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ show.abc | tex }}
$$

Your map sends the point $(x, y)$ to a point with $x' = {{ show.x_formula }}$. Put it to the test on the matches:

$$
M \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ M | tex }} {{ show.abc | tex }} = {{ xs | tex }}
$$

Row $i$ of this product is $a\,x_i + b\,y_i + c$, the $x'$ that the map gives to the point of match $i$. All three come out as the matches ask. Any solution of a linear system can be checked like this, and the check needs neither $U$ nor the multipliers.

## Two ways to lose it

**The right-hand side left behind.** $z$ is not $x'$. Its second entry is

$$
z_2 = {{ show.zx_work[0] }} = {{ show.zx[1] }}
$$

and its third uses the second as that step left it:

$$
z_3 = {{ show.zx_work[1] }} = {{ show.zx[2] }}
$$

Solve the system with $U$ on the left and $x'$ itself on the right, and you get a row that is right for one match only. Row 1 was never changed, so it still sends your first point to the right $x'$. Your second point it sends to $x' = {{ show.stale_x2 }}$ where the match asks for ${{ xs[1] }}$. The matrix and the right-hand side are two halves of the same equations, and a step made on one half only leaves another system.

**Starting at the top.** The first row of $U$ holds all three unknowns. Reading $a = z_1 / u_{11} = {{ show.top_a }}$ off it treats $b$ and $c$ as zero. Only the last row can be solved on its own, so the substitution runs from the bottom up: $c$, then $b$, then $a$.

## Next

The map has a second row, $(d, e, f)$. Its system has the same matrix $M$, with the $y$ coordinates of the landing points on the right. Eliminating again would give the same $U$ and the same three multipliers. All that is new in the second system is its right-hand side.

## Upper triangular

![The whole elimination: $M$, then $M_1$, then $U$. Each step clears the orange entries with the blue pivot. $U$ ends with zeros below its diagonal and its three pivots on it.](figure:whole_elimination)

$$
U = {{ show.U | tex }} \qquad \ell_{32} = {{ show.l32 }}
$$

Your pivots are ${{ show.pivots[0] }}$, ${{ show.pivots[1] }}$ and ${{ show.pivots[2] }}$. Now read the rows of $U$ as equations for the first row of the map. The right-hand sides are still to come:

$$
\begin{aligned} {{ show.U_rows[0] }} &= \dots \\ {{ show.U_rows[1] }} &= \dots \\ {{ show.U_rows[2] }} &= \dots \end{aligned}
$$

Look at the last equation: it holds a single unknown. That is what the elimination was for.

## Pivots come from the changed matrix

Your second pivot is ${{ show.pivots[1] }}$: the entry that the first step left in row 2. In $M$, that place held ${{ show.y2 }}$. Only the first pivot can be read from $M$ as it was given. Every later pivot was changed by the steps before it, and $\ell_{32}$ is made of changed entries too.

The second step also changed the whole of row 3: its last entry went from ${{ show.last_before }}$ to ${{ show.pivots[2] }}$, the third pivot.

## No row was rescaled

Divide each row of $U$ by its pivot, and you get

$$
{{ show.scaled | tex }}
$$

This is also the left side of a correct system, and some textbooks make this last step too. But the pivots are gone from it. The next steps need $U$ as it is. And the product of the three pivots, here ${{ show.pivot_product }}$, is a number that a later problem of this block gives a meaning to.

## The third pivot and your three points

If your three points were on one line, the third pivot would come out as zero, and the last equation would lose its only unknown: three matches on a line do not fix an affine map. Your points are not on a line, your third pivot is ${{ show.pivots[2] }}$, and the elimination went through.

![Left: your three points, not on a line; your third pivot is ${{ show.pivots[2] }}$. Middle: three points on one line. Right: their $U$, from the same steps. Its whole last row is zero, so the last equation holds no unknown at all.](figure:on_a_line)

## Next

$U$ is only the left side of a system. The right-hand sides have not moved yet.

## One unknown stands alone

![The whole elimination. Each step clears the orange entries with the blue pivot. $U$ has zeros below its diagonal and its three pivots on it.](figure:whole_elimination)

Read the rows of $U$ as equations for the first row of the map. The right-hand sides are still to come:

$$
\begin{aligned} {{ show.U_rows[0] }} &= \dots \\ {{ show.U_rows[1] }} &= \dots \\ {{ show.U_rows[2] }} &= \dots \end{aligned}
$$

The last equation holds a single unknown. That is what the elimination was for.

Your pivots are ${{ show.pivots[0] }}$, ${{ show.pivots[1] }}$ and ${{ show.pivots[2] }}$. Only the first can be read from $M$: in the place of the second, $M$ has ${{ show.y2 }}$, and the first step changed it. So ${\ell_{32} = {{ show.l32 }}}$ comes from changed entries too. The product of the three pivots, here ${{ show.pivot_product }}$, is a number that a later problem explains, *Undoing a Warp*.

## When the last pivot is zero

The last pivot is zero exactly when the three points are on one line. The third point then adds nothing new: its row of $M$ is a combination of the other two, and elimination clears all of it. The last equation holds no unknown at all, so three matches on a line do not fix an affine map.

![Left: your three points, not on a line. Middle: three points on one line. Right: their $U$, with a last row of zeros (red).](figure:on_a_line)

## Next

$U$ is only the left side of a system. The right-hand sides have not moved yet.

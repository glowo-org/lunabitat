## Upper triangular

$$
U = {{ show.U | tex }} \qquad \ell_{32} = {{ show.l32 }}
$$

The pivots are ${{ show.pivots[0] }}$, ${{ show.pivots[1] }}$ and ${{ show.pivots[2] }}$. Read as equations for the first row of the map, with the right-hand sides still to come, the rows of $U$ say

$$
\begin{aligned} {{ show.U_rows[0] }} &= \dots \\ {{ show.U_rows[1] }} &= \dots \\ {{ show.U_rows[2] }} &= \dots \end{aligned}
$$

The last equation holds a single unknown. That is what the elimination was for.

## Pivots come from the changed matrix

The second pivot is ${{ show.pivots[1] }}$, the entry that the first step left in row 2. In $M$ that place held ${{ show.y2 }}$. Only the first pivot can be read off $M$ as it was given. Every later one has been changed by the steps before it, and $\ell_{32}$ is made of changed entries too.

The second step changed the whole of its row as well: it took the last entry of row 3 from ${{ show.last_before }}$ to ${{ show.pivots[2] }}$, the third pivot.

## No row was rescaled

Divide each row of $U$ by its pivot and you get

$$
{{ show.scaled | tex }}
$$

which is the left side of a correct system too, and some textbooks go that far. But the pivots are gone from it. Checkpoint 4 needs $U$ as it stands, and the product of the three pivots, here ${{ show.pivot_product }}$, is a number that a later problem of this block gives a meaning to.

## The third pivot and your three points

Had your three points been on one line, the third pivot would have come out as zero, and the last equation would have lost its only unknown: three matches on a line do not fix an affine map. Your points are not on a line, the third pivot is ${{ show.pivots[2] }}$, and the elimination went through.

## Next

$U$ is only the left side of a system. The right-hand sides have not moved yet.

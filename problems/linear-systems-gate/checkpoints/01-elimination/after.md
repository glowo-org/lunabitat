## What the result shows

$$
L = {{ show.L | tex }} \qquad U = {{ show.U | tex }}
$$

Below its diagonal, $L$ keeps the three multipliers as they were subtracted: ${{ show.l21 }}$ and ${{ show.l31 }}$ cleared the first column, ${{ show.l32 }}$ the second. Read $K = LU$ row by row and it undoes the elimination: row 2 of $K$ is ${{ show.l21 }}$ times row 1 of $U$ plus row 2 of $U$. With the signs of the multipliers turned, that product is no longer $K$.

The right-hand side went through the same three steps as the matrix, from ${{ rhs | tex }}$ to ${{ show.z | tex }}$. The last row of $U$ then holds one unknown, ${{ show.last }}$, and back substitution climbs from there:

$$
\begin{bmatrix} {{ show.names | join(" \\\\ ") }} \end{bmatrix} = {{ show.row | tex }}
$$

So the warp sends $(x, y)$ to a point with ${{ "x'" if which == "x" else "y'" }} = {{ show.formula }}$, and the three matches agree with it.

$U$ was not asked for, but the row came out of it. Its pivots are ${{ show.pivots | join("$, $") }}$. None of them is zero, so this row of the warp is the only one that fits. The last checkpoint comes back to what happens when one is.

If this checkpoint cost you more than it should, the practice problem for it is *Three Matches, One Affine Map*.

## Next

The whole warp, and what it does to an area.

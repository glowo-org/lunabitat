## What the result shows

![$L$ times $U$ is $K$. The multipliers (orange) sit in $L$ where $U$ has the zeros they made; the pivots of $U$ are blue.](figure:lu_product)

Look at $L$ below its diagonal. It keeps the three multipliers, each in the place of the entry it cleared: ${{ show.l21 }}$ and ${{ show.l31 }}$ cleared the first column, ${{ show.l32 }}$ the second. Multiply $L$ by $U$ and you get $K$ back. For example, row 2 of $K$ is ${{ show.l21 }}$ times row 1 of $U$, plus row 2 of $U$. With the signs of the multipliers changed, the product is no longer $K$.

The right-hand side took the same three steps as the matrix: ${{ rhs | tex }}$ became ${{ show.z | tex }}$. Then the last row of $U$ has one unknown left, ${{ show.last }}$, and back substitution works upward from there:

$$
\begin{bmatrix} {{ show.names | join(" \\\\ ") }} \end{bmatrix} = {{ show.row | tex }}
$$

So the warp sends $(x, y)$ to a point with ${{ "x'" if which == "x" else "y'" }} = {{ show.formula }}$.

![The source points, and the lines on which ${{ "x'" if which == "x" else "y'" }} = {{ show.formula }}$ takes the value of a match. Each point sits on the line of its own match.](figure:row_levels)

In the figure, every point of one gray line gets the same ${{ "x'" if which == "x" else "y'" }}$. The row fits the three matches: each source point is on the line of the value its match gave.

$U$ was not asked for, but the row came out of it. Its pivots are ${{ show.pivots | join("$, $") }}$. None of them is zero, so this is the only row that fits the three matches. The last checkpoint comes back to what happens when a pivot is zero.

If this checkpoint was harder than it should be, the practice problem for it is *Three Matches, One Affine Map*.

## Next

The whole warp, and what it does to an area.

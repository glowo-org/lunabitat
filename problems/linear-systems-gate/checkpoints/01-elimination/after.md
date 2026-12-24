## $L$ keeps the steps

![$L$ times $U$ is $K$. The multipliers (orange) sit in $L$ where $U$ has the zeros they made; the pivots of $U$ are blue.](figure:lu_product)

Each number of $L$ below the diagonal is a multiplier, in the place of the entry it cleared: ${{ show.l21 }}$ and ${{ show.l31 }}$ cleared the first column, ${{ show.l32 }}$ the second. So $L$ says which steps turned $K$ into $U$.

The right-hand side takes the same steps. Then the last row of $U$ has one unknown left, and from there you work upward:

$$
{{ rhs | tex }} \;\longrightarrow\; {{ show.z | tex }} \qquad { {{ show.last }} } \qquad \begin{bmatrix} {{ show.names | join(" \\\\ ") }} \end{bmatrix} = {{ show.row | tex }}
$$

So the warp sends $(x, y)$ to a point with ${{ "x'" if which == "x" else "y'" }} = {{ show.formula }}$. No pivot of $U$ is zero, so this is the only row that fits the three matches.

The slip here is the sign of a multiplier. It says how many times you take a row **away**. If you added ${{ show.l21[1:] if show.l21.startswith('-') else '-' ~ show.l21 }}$ times row 1 to row 2, the multiplier is ${{ show.l21 }}$.

If this checkpoint was harder than it should be, the practice problem for it is *Three Matches, One Affine Map*.

## Next

The whole warp, and what it does to an area.

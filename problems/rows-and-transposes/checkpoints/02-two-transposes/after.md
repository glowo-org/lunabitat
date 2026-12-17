## The order is reversed

$$
(AB)^\top = B^\top A^\top = {{ Bt | tex }} {{ At | tex }} = {{ C | tex }}
$$

The transpose of a product is the product of the transposes **in the opposite order**. The long way agrees:

$$
A = {{ A | tex }} \qquad B = {{ B | tex }} \qquad AB = {{ AB | tex }}
$$

and $AB$, transposed, is the matrix above. If you stop one step early, you give the library $AB$ itself, and it reads that as the stored form of some other map.

The two matrices multiplied in the order they were given make

$$
A^\top B^\top = {{ At | tex }} {{ Bt | tex }} = {{ C_swapped | tex }}
$$

That is $(BA)^\top$: the stored form of "first $A$, then $B$". The two maps run in the wrong order, and the letter lands somewhere else.

![Green: where $e_1$ and $e_2$ land after "first $B$, then $A$", the map you were asked for, and the letter F with them. Red, dashed: the same after "first $A$, then $B$". The letter may come out almost flat; the arrows still show the map.](figure:wrong_order)

## Why: follow a table

Take any table $P$ of row-points, such as the corners of the letter F. Checkpoint 1 showed how it goes through a map: multiply it on the right by the transposed matrix. Send it through $B$, then send the result through $A$:

$$
(P\,B^\top)\,A^\top = P\,(B^\top A^\top)
$$

![The letter F as a table $P$ of its corners, sent through $B$ and then through $A$. The letter can be squeezed almost flat; the arrows still show where $e_1$ and $e_2$ go so far.](figure:chain)

You may move the brackets, so the two steps are one product with $B^\top A^\top$. But the two steps together are also the single map $AB$, and a table goes through it as $P\,(AB)^\top$. Both are true for every table $P$, so the two matrices are equal: $(AB)^\top = B^\top A^\top$.

A column meets its maps from right to left: in $ABx$, the vector meets $B$ first. A row meets them from left to right: in $x^\top B^\top A^\top$, the vector still meets $B$ first. Transposing reverses the order of the factors and transposes each one.

## Why: count rows and columns

Let $A$ have $m$ rows and $n$ columns, and $B$ have $n$ rows and $k$ columns, so that $AB$ exists. Then $B^\top$ has $k$ rows and $n$ columns, and $A^\top$ has $n$ rows and $m$ columns. So $B^\top A^\top$ fits. $A^\top B^\top$ would need $m = k$, and usually you cannot even form it.

![Drawn for $m = 2$, $n = 3$, $k = 4$. Top: $B^\top A^\top$ fits. Bottom: $A^\top B^\top$ does not.](figure:shapes_fit)

With two square matrices, like yours, you can form both orders. That is exactly when the wrong one goes unnoticed.

The rule of checkpoint 1 was this rule already. A point $p$ is a matrix with one column, and $(Mp)^\top = p^\top M^\top$ is the transpose of a product, with its order reversed.

## Next

A dot product is a product of two matrices too, a very small one. Seen that way, the transpose has a second job, and it is the more useful one.

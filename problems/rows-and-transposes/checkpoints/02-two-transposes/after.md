## The order turns round

$$
(AB)^\top = B^\top A^\top = {{ Bt | tex }} {{ At | tex }} = {{ C | tex }}
$$

The transpose of a product is the product of the transposes **in the opposite order**. The long way agrees:

$$
A = {{ A | tex }} \qquad B = {{ B | tex }} \qquad AB = {{ AB | tex }}
$$

and $AB$ transposed is the matrix above. Stop there one step early and you hand the library $AB$ itself, which it would use as the stored form of some other map.

The two matrices multiplied in the order in which they were given make

$$
A^\top B^\top = {{ At | tex }} {{ Bt | tex }} = {{ C_swapped | tex }}
$$

That is $(BA)^\top$: the stored form of "$A$, then $B$", the two maps in the wrong order.

## Why: follow a table

Checkpoint 1 said how a table $P$ of row-points goes through a map: multiply it on the right by the transposed matrix. Send it through $B$, then send the result through $A$:

$$
(P\,B^\top)\,A^\top = P\,(B^\top A^\top)
$$

The brackets may be moved, so the two steps are one product with $B^\top A^\top$. But the two steps are also the single map $AB$, which a table goes through as $P\,(AB)^\top$. Both hold for every table $P$, so the two matrices are the same: $(AB)^\top = B^\top A^\top$.

A column meets its maps from right to left: in $ABx$, the vector sees $B$ first. A row meets them from left to right: in $x^\top B^\top A^\top$, the vector still sees $B$ first. Transposing turns the whole line round, each factor included.

## Why: count rows and columns

Let $A$ have $m$ rows and $n$ columns and $B$ have $n$ rows and $k$ columns, so that $AB$ exists. Then $B^\top$ has $k$ rows and $n$ columns, and $A^\top$ has $n$ rows and $m$ columns: $B^\top A^\top$ fits. $A^\top B^\top$ would need $m = k$, and usually cannot even be formed. With two square matrices, such as yours, both orders can be formed, and that is exactly when the wrong one goes unnoticed.

The rule of checkpoint 1 was this rule already. A point $p$ is a matrix with one column, and $(Mp)^\top = p^\top M^\top$ is the transpose of a product, with its order turned round.

## Next

A dot product is a product of two matrices as well, a very small one. Seen that way, the transpose has a second job, and it is the more useful of the two.

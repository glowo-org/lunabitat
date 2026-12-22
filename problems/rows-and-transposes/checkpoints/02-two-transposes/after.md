## The order is reversed

$$
(AB)^\top = B^\top A^\top = {{ Bt | tex }} {{ At | tex }} = {{ C | tex }}
$$

The transpose of a product is the product of the transposes **in the opposite order**.

## Why: follow a table

Take any table $P$ with one point per row. Send it through $B$, then send the result through $A$. Each map multiplies on the right, transposed, and in a product you may move the brackets:

$$
(P\,B^\top)\,A^\top = P\,(B^\top A^\top)
$$

But the two steps together are the single map $AB$, and it moves the table as $P\,(AB)^\top$. Both are true for every table $P$, so $(AB)^\top = B^\top A^\top$. A row meets its maps from left to right: $B$ comes first, so $B^\top$ stands next to $P$.

## The order they were given in

$$
A^\top B^\top = {{ At | tex }} {{ Bt | tex }} = {{ C_swapped | tex }}
$$

This is $(BA)^\top$: the two maps in the wrong order. When $A$ and $B$ are not square, the shapes usually do not fit, and you notice. With square matrices, like yours, both products exist and nothing warns you.

## Next

So far the transpose moved tables of points. It has a second job, inside a dot product.

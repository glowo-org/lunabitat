## Six numbers for nine pixels

![Your patch as a column times a row: the light on each row (blue) times the stripes (orange).](figure:stripes_split)

The top row of the patch is $c_1\,r^\top$, so the stripes are the top row divided by $c_1 = {{ stripes.top }}$. Every other row is the same stripes under another light. Row 2 starts with ${{ one.first_col[1] }}$, and ${{ one.first_col[1] }}$ divided by the first stripe, ${{ one.r[0] }}$, is its light, ${{ one.c[1] }}$. Row 3 works in the same way:

$$
c = {{ one.c | tex }} \qquad r^\top = \begin{bmatrix} {{ one.r | join(' & ') }} \end{bmatrix}
$$

**In one layer, every row is a multiple of one row, and every column is a multiple of one column.** Here row 2 is ${{ one.c[1] }}\,r^\top$ and row 3 is ${{ one.c[2] }}\,r^\top$, and column 2 is ${{ one.col_ratio }}$ times column 1. Elimination would leave one pivot: a layer is a matrix of [rank 1](concept:rank-nullspace).

That is why it is cheap. Six numbers hold your nine pixels, and $m + n$ numbers hold a layer with $m$ rows and $n$ columns.

## The slip

The slip is to take the first column and the first row of the patch as they stand, $({{ one.first_col | join(', ') }})$ and $({{ one.first_row | join(', ') }})$. Each of them is too large: the column $r_1 = {{ one.r[0] }}$ times, the row $c_1 = {{ one.c[0] }}$ times. So every pixel of their product comes out $c_1 r_1 = {{ one.corner }}$ times too large.

## Where the size goes

You were given $c_1$ because the size of a layer can sit in $c$ or in $r$. The singular value decomposition settles this in its own way. It gives both vectors the length 1, and writes the size as one number in front:

$$
A = \sigma\,u\,v^\top, \qquad u = \frac{c}{\lVert c \rVert}, \quad v = \frac{r}{\lVert r \rVert}, \quad \sigma = \lVert c \rVert\,\lVert r \rVert = \sqrt{ {{ one.cc }} } \cdot \sqrt{ {{ one.rr }} } = {{ one.sigma }}
$$

This $\sigma$ is the only singular value of your patch that is not zero. It is the strength of the layer.

## Next

A patch of a real photo is not one layer. Next you look for the one layer that comes closest to such a patch.

{%- set sh = colour.show -%}
## The matrix, read by its rows

$T$ is the inverse of $P$:

$$
T = P^{-1} = {{ sh.T | tex }}
$$

Read it by its rows, as *Where the Basis Lands* read a colour matrix. Each row says which channels one coordinate uses, and how much:

$$
c_1 = {{ sh.luma_formula }} \qquad c_2 = {{ sh.chroma_formulas[0] }} \qquad c_3 = {{ sh.chroma_formulas[1] }}
$$

Add the numbers of the first row: the sum is 1. Your luma is a weighted mean of the channels. Add the numbers of the second row, or of the third: the sum is 0. This is not a coincidence. A grey pixel $(1, 1, 1)$ is the basis vector $p_1$, so its coordinates must be $(1, 0, 0)$: all luma and no chroma. And a row of $T$ times $(1, 1, 1)$ is the sum of that row.

The same holds for every basis vector. Row 1 of $T$ gives 1 on $p_1$ and 0 on $p_2$ and $p_3$. Row 2 gives 1 on $p_2$ and 0 on the other two. In one line:

$$
T P = I
$$

So each row of $T$ measures one coordinate, and it ignores the other two basis vectors.

## Your pixel

$$
c = T x = {{ sh.c | tex }}
$$

![The same pixel as two lists of numbers: its RGB values, and its coordinates in your basis.](figure:two_lists)

The coordinates are a recipe. Take the three basis vectors in these amounts, and you get the pixel back:

$$
x = {{ sh.recipe }}
$$

![Your pixel, built from its coordinates. The first part is grey: three equal bars. The two chroma parts move the channels away from that grey, some up and some down.](figure:recipe)

## Which matrix goes which way

$P$ and $P^{-1}$ are easy to confuse, because $P$ is "the matrix of the new basis". Remember what its columns are: the new basis vectors, written in RGB. So $P$ gives RGB numbers, and it must be fed coordinates:

$$
\text{coordinates} \ \xrightarrow{\ P\ }\ \text{RGB} \qquad\qquad \text{RGB} \ \xrightarrow{\ P^{-1}\ }\ \text{coordinates}
$$

If you put your RGB numbers into $P$, you get $Px = ({{ sh.Px | join(", ") }})$. That is the RGB value of some other pixel, the one with luma {{ colour.x[0] }} and chroma {{ colour.x[1] }} and {{ colour.x[2] }}.

The dot products of $x$ with the basis vectors are not its coordinates either. They are $({{ sh.dots | join(", ") }})$, not $({{ sh.c | join(", ") }})$. Dot products give the coordinates only when the basis vectors have length 1 and stand at right angles to each other. Yours do not. A later problem of this block is about the bases that do.

## Next

You can now go from RGB into luma and chroma, and $P$ takes you back. Between these two steps you can do something to the pixel while it is written in luma and chroma. The next checkpoint does that.

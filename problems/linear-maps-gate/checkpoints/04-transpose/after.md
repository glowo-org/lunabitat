## For points in rows, the map is transposed

$$
W = (AB)^\top = B^\top A^\top = {{ show.Bt | tex }} {{ show.At | tex }} = {{ show.W | tex }}
$$

First $B$, then $A$ sends a point $p$ to $ABp$. In the table that point is a row, so transpose it. That reverses the order of the product:

$$
(ABp)^\top = p^\top B^\top A^\top
$$

The matrices now stand to the right of the point, and $B$, which acts first, is still the one next to it.

![Your patch before (dashed) and after `P @ W` (purple). The number at each purple corner is its row in `P_new`.](figure:rows_move)

The first row of your table is the corner $Q$. The first row of `P @ W` is $\left({{ show.ABq | join(', ') }}\right)$, and that is the point $ABQ$.

The slip here is to forget the transpose. `P @ (A @ B)` runs too, because the shapes fit, but it sends every point $p$ to $(AB)^\top p$ instead of $ABp$.

If this checkpoint was harder than it should be, the practice problem for it is *Points as Rows*.

## The block is done

With this gate accepted, the block *Matrices as linear maps* is behind you.

The next block is *Linear systems, inverses and determinants*, and it starts with *Three Matches, One Affine Map*. That problem takes checkpoint 1 of this gate one step further. Here, two points and their images gave you a map with no shift. There, three points and their images fix a map with a shift, and you find it by solving a system of equations by elimination.

## What the result shows

The warp makes two steps, one after the other: first $A$, then the shift $t$. The way back undoes them in the opposite order. It takes $t$ off, then undoes $A$:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![The way back from the pixel $w$: first take $t$ off (teal), then undo $A$ (purple). You arrive at the source point $z$.](figure:way_back)

For your pixel: $w - t = ({{ show.moved | join(", ") }})$, and $A^{-1}$ sends that to

$$
z = \left({{ show.source | join(", ") }}\right)
$$

Put $z$ into $G$ and it lands on $({{ pixel | join(", ") }})$.

To get $A^{-1}$, swap the two diagonal entries of $A$, change the signs of the other two, and divide every entry by $\det A = {{ show.det }}$:

$$
A^{-1} = {{ show.inv_det }} {{ show.adj | tex }} \qquad N = {{ show.N | tex }}
$$

The shift of $N$ is $-A^{-1} t = \left({{ show.back | join(", ") }}\right)$, not $-t = ({{ show.minus_t | join(", ") }})$. On the way back, the shift is taken off before $A^{-1}$ acts, so it goes through $A^{-1}$ like everything else.

The division by $\det A$ links this checkpoint to the last one. The warp multiplies every area by ${{ show.det }}$, so the way back multiplies it by ${{ show.inv_det }}$. A warp with the determinant 0 has no way back at all.

If this checkpoint was harder than it should be, the practice problem for it is *Undoing a Warp*.

## Next

A second estimate of a warp, and something wrong with it.

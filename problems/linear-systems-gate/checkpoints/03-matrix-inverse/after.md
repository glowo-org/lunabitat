## The shift comes off first

The warp makes two steps: first $A$, then the shift $t$. The way back undoes the last step first. It takes $t$ off, then undoes $A$:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![The way back from the pixel $w$: first take $t$ off (teal), then undo $A$ (purple). You arrive at the source point $z$.](figure:way_back)

For your pixel, $w - t = ({{ show.moved | join(", ") }})$, and $A^{-1}$ sends that to $z = \left({{ show.source | join(", ") }}\right)$.

The same two steps give the matrix. Its first two columns are $A^{-1}$, its last column is $-A^{-1} t$:

$$
A^{-1} = {{ show.inv_det }} {{ show.adj | tex }} \qquad N = {{ show.N | tex }}
$$

The slip here is to write $-t = ({{ show.minus_t | join(", ") }})$ in the last column of $N$. The shift comes off before $A^{-1}$ acts, so $A^{-1}$ acts on it too, and the column is $\left({{ show.back | join(", ") }}\right)$.

If this checkpoint was harder than it should be, the practice problem for it is *Undoing a Warp*.

## Next

A second estimate of a warp, and something wrong with it.

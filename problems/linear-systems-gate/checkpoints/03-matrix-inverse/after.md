## What the result shows

The warp does two things in a row: $A$, then the shift $t$. The way back undoes them last step first. It takes $t$ off, then undoes $A$:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

$A^{-1}$ has the diagonal of $A$ swapped, the other two entries with their signs changed, and every entry divided by $\det A = {{ show.det }}$:

$$
A^{-1} = {{ show.inv_det }} {{ show.adj | tex }} \qquad N = {{ show.N | tex }}
$$

The shift of $N$ is $-A^{-1} t = \left({{ show.back | join(", ") }}\right)$. It is not $-t = ({{ show.minus_t | join(", ") }})$: on the way back the shift is taken off before $A^{-1}$ acts, so it goes through $A^{-1}$ like everything else.

For the output pixel $({{ pixel | join(", ") }})$: $w - t = ({{ show.moved | join(", ") }})$, and $A^{-1}$ sends that to

$$
\left({{ show.source | join(", ") }}\right)
$$

Put this point back into $G$ and it lands on $({{ pixel | join(", ") }})$. The division by $\det A$ is where checkpoint 2 comes in: the warp multiplies every area by ${{ show.det }}$, so the way back multiplies it by ${{ show.inv_det }}$, and a warp with the determinant 0 has no way back at all.

If this checkpoint cost you more than it should, the practice problem for it is *Undoing a Warp*.

## Next

A second estimate of a warp, and something wrong with it.

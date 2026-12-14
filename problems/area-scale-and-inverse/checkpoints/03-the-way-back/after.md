{%- set fwd = affine.mode == "forward" -%}
{%- set g = "M" if fwd else "N" -%}
{%- set q = "N" if fwd else "M" -%}
{%- set sh = affine.show -%}
## The last step is undone first

Your ${{ g }}$ does two things to a point $z$. It multiplies it by the block $A$, then it adds the shift $t$:

$$
w = A z + t \qquad A = {{ sh.A | tex }} \qquad t = {{ sh.t | tex }}
$$

To get from $w$ back to $z$, take the shift off first, and undo $A$ after that:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

So the way back has the block $A^{-1}$ and the shift $-A^{-1} t$. For your numbers, $\det A = {{ sh.det_work }} = {{ sh.det }}$ and

$$
A^{-1} = {% if sh.det < 0 %}-{% endif %}\frac{1}{ {{ sh.det | abs }} } {{ sh.adj | tex }} = {{ sh.Ainv | tex }} \qquad -A^{-1} t = -{{ sh.Ainv | tex }} {{ sh.t | tex }} = {{ sh.tinv | tex }}
$$

$$
{{ q }} = {{ sh.inverse | tex }}
$$

## Not $-t$

The last column of ${{ q }}$ is $({{ sh.tinv | join(", ") }})$, and not $-t = ({{ sh.minus_t | join(", ") }})$. A matrix with $A^{-1}$ as its block and $-t$ as its last column undoes $A$ first and the shift after that: the two steps in the order in which they were made. But the shift was made last, so it comes off first, and $A^{-1}$ then acts on what was taken off, as on everything else. *Order of Composition* met the same thing in a turn about a centre, whose last column was $c - Rc$ and not something with $c$ alone.

One point is enough to tell the two apart. ${{ g }}$ sends the origin to $t$, so the way back has to send $t$ to the origin. ${{ q }}$ does: $A^{-1} t - A^{-1} t = 0$. The matrix with $-t$ sends it to $A^{-1} t - t = ({{ sh.back_wrong | join(", ") }})$.

## Two slips in the formula

**The division.** Without it, the swapped matrix times $A$ is

$$
{{ sh.adj | tex }} {{ sh.A | tex }} = {{ [[sh.det, 0], [0, sh.det]] | tex }}
$$

which is ${{ sh.det }}$ times the identity: a point $x$ does not come back to $x$ but to ${{ sh.det }}\,x$. The areas say the same. The swapped matrix has the determinant of $A$ itself, ${{ sh.det }}$, where the way back needs ${{ sh.det_inverse }}$.

**The swap.** Change the two signs, leave the diagonal in place, and the product with $A$ is

$$
{{ sh.no_swap | tex }} {{ sh.A | tex }} = {{ sh.no_swap_product | tex }}
$$

which no division turns into the identity. It would do so only for a matrix whose two diagonal entries are equal.

Both slips show in one line of arithmetic: multiply what you believe to be $A^{-1}$ by $A$.

## The point

{% if fwd -%}
The output pixel $w = ({{ affine.w | join(", ") }})$ comes from the point $z$ of the source with $Az + t = w$.
{%- else -%}
The keypoint at $w = ({{ affine.w | join(", ") }})$ in the source is where the loop reads for the output pixel $z$ with $Az + t = w$, and that pixel is where the keypoint shows in the output.
{%- endif %} Take the shift off, $w - t = ({{ sh.s | join(", ") }})$, and undo $A$:

$$
z = A^{-1}(w - t) = {{ sh.Ainv | tex }} {{ sh.s | tex }} = {{ sh.z | tex }}
$$

Send it through ${{ g }}$ and it lands on $({{ affine.w | join(", ") }})$ again.

For one point the inverse is not needed at all. $Az = w - t$ is a system of two equations,

$$
{{ sh.eq1 }} = {{ sh.s[0] }} \qquad {{ sh.eq2 }} = {{ sh.s[1] }}
$$

and elimination gives the same $z$ without a single entry of $A^{-1}$.

**Solve or invert?** For a system $Mx = b$, code solves and does not invert: `np.linalg.solve(M, b)`, not `np.linalg.inv(M) @ b`. Forming the inverse costs about three times the factorisation $M = LU$ of *Three Matches, One Affine Map*, multiplying by it afterwards is no cheaper than the two triangular solves, and in floating point the answer is less accurate. A warp is the exception worth naming. There the inverse is itself what the loop needs, one small matrix to hand to the library or to compose with other maps, and with two or three rows neither cost nor accuracy is at stake.

<!-- page -->

## With a third row

*Order of Composition* gave such a map a third row, $(0, 0, 1)$, so that maps with shifts could be multiplied like any others. The way back is then the inverse of a matrix with three rows and three columns, and in blocks it reads

$$
\begin{bmatrix} A & t \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} t \\ 0 & 1 \end{bmatrix}
$$

Multiply the two to see it: the block is $A^{-1} A = I$, and the last column is $A^{-1} t - A^{-1} t = 0$. With your numbers,

$$
{{ sh.inverse3 | tex }} {{ sh.G3 | tex }} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

## What libraries do with it

**`cv2.warpAffine(src, M, size)`** takes the map from the source to the output. It inverts it, as you did, and then loops over the pixels of the output. With the flag `cv2.WARP_INVERSE_MAP` it takes the matrix as the map from the output to the source and skips the inversion. A matrix handed over for the wrong direction raises no error: the picture turns the other way and shifts to another place.

**`cv2.invertAffineTransform(M)`** returns the matrix of this checkpoint, $A^{-1}$ with $-A^{-1} t$ beside it.

**Labels go forward, pixels come back.** When an augmentation warps a training image, its keypoints and the corners of its boxes are points of the source, and they go through the map from the source to the output. The pixels are fetched with the map from the output to the source. A pipeline needs both matrices and must not mix them up.

**The way back scales by $1 / \det A$.** From $A^{-1} A = I$ and the rule for a product, $\det(A^{-1}) \cdot \det A = 1$. Your block has the determinant ${{ sh.det }}$, and its inverse ${{ sh.det_inverse }}$. A warp that enlarges a picture is computed with a map that shrinks.

## Next

The formula for the inverse divides by $ad - bc$. The last checkpoint looks at a matrix that may leave nothing to divide by.

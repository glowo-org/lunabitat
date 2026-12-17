{%- set fwd = affine.mode == "forward" -%}
{%- set g = "M" if fwd else "N" -%}
{%- set q = "N" if fwd else "M" -%}
{%- set sh = affine.show -%}
## The last step is undone first

Your ${{ g }}$ does two things to a point $z$. First it multiplies it by the block $A$, then it adds the shift $t$:

$$
w = A z + t \qquad A = {{ sh.A | tex }} \qquad t = {{ sh.t | tex }}
$$

To get from $w$ back to $z$, take the shift off first, and undo $A$ after that:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![Your point, on the way there and on the way back. Left: ${{ g }}$ multiplies by $A$, then adds $t$. Right: ${{ q }}$ takes $t$ off, then undoes $A$. The step that was done last is undone first.](figure:the_way_back)

So the way back has the block $A^{-1}$ and the shift $-A^{-1} t$. For your numbers, $\det A = {{ sh.det_work }} = {{ sh.det }}$ and

$$
A^{-1} = {% if sh.det < 0 %}-{% endif %}\frac{1}{ {{ sh.det | abs }} } {{ sh.adj | tex }} = {{ sh.Ainv | tex }} \qquad -A^{-1} t = -{{ sh.Ainv | tex }} {{ sh.t | tex }} = {{ sh.tinv | tex }}
$$

$$
{{ q }} = {{ sh.inverse | tex }}
$$

## Not $-t$

The last column of ${{ q }}$ is $({{ sh.tinv | join(", ") }})$, not $-t = ({{ sh.minus_t | join(", ") }})$. A matrix with the block $A^{-1}$ and the last column $-t$ undoes $A$ first and the shift after that: in the same order in which the steps were made. But the shift was made last, so it has to come off first. *Order of Composition* met the same thing in a turn about a centre: its last column was $c - Rc$, not $c$ or $-c$.

One point is enough to tell the two apart. ${{ g }}$ sends the origin to $t$, so the way back must send $t$ to the origin. ${{ q }}$ does: $A^{-1} t - A^{-1} t = 0$. The matrix with $-t$ sends it to $A^{-1} t - t = ({{ sh.back_wrong | join(", ") }})$.

![The test with the origin. ${{ g }}$ sends $0$ to $t$ (teal), and ${{ q }}$ brings $t$ back to $0$ (green). The matrix with $-t$ as its last column sends $t$ to $A^{-1}t - t$ instead (gray, dashed).](figure:origin_test)

## Two slips in the formula

**Forgetting the division.** The swapped matrix alone, times $A$, gives

$$
{{ sh.adj | tex }} {{ sh.A | tex }} = {{ [[sh.det, 0], [0, sh.det]] | tex }}
$$

This is ${{ sh.det }}$ times the identity: a point $x$ does not come back to $x$, but to ${{ sh.det }}\,x$. The areas tell you the same thing. The swapped matrix has the same determinant as $A$, ${{ sh.det }}$, but the way back needs ${{ sh.det_inverse }}$.

**Forgetting the swap.** Change the two signs but leave the diagonal as it is, and the product with $A$ is

$$
{{ sh.no_swap | tex }} {{ sh.A | tex }} = {{ sh.no_swap_product | tex }}
$$

No division turns this into the identity. That would work only for a matrix whose two diagonal entries are equal.

One line of arithmetic finds both slips: multiply what you think is $A^{-1}$ by $A$, and check that you get $I$.

## The point

{% if fwd -%}
The output pixel $w = ({{ affine.w | join(", ") }})$ comes from the point $z$ of the source with $Az + t = w$.
{%- else -%}
The loop fills the output pixel $z$ with the colour at $Az + t$. So the keypoint at $w = ({{ affine.w | join(", ") }})$ shows at the pixel $z$ with $Az + t = w$.
{%- endif %} Take the shift off, $w - t = ({{ sh.s | join(", ") }})$, and undo $A$:

$$
z = A^{-1}(w - t) = {{ sh.Ainv | tex }} {{ sh.s | tex }} = {{ sh.z | tex }}
$$

Send it through ${{ g }}$ and it lands on $({{ affine.w | join(", ") }})$ again.

For one point you do not need the inverse at all. $Az = w - t$ is a system of two equations,

$$
{{ sh.eq1 }} = {{ sh.s[0] }} \qquad {{ sh.eq2 }} = {{ sh.s[1] }}
$$

and elimination gives the same $z$ without computing $A^{-1}$.

**Solve or invert?** For a system $Mx = b$, code solves and does not invert: `np.linalg.solve(M, b)`, not `np.linalg.inv(M) @ b`. Computing the inverse costs about three times as much as the factorisation $M = LU$ of *Three Matches, One Affine Map*. Multiplying by it afterwards is no faster than the two triangular solves, and in floating point the answer is less accurate. A warp is the exception. There the inverse itself is what the loop needs: one small matrix to hand to the library, or to combine with other maps. With two or three rows, neither the cost nor the accuracy is a problem.

<!-- page -->

## With a third row

*Order of Composition* gave such a map a third row, $(0, 0, 1)$, so that maps with shifts can be multiplied like any other matrices. Then the way back is the inverse of a matrix with three rows and three columns. Written in blocks:

$$
\begin{bmatrix} A & t \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} t \\ 0 & 1 \end{bmatrix}
$$

Multiply the two to check it: the block is $A^{-1} A = I$, and the last column is $A^{-1} t - A^{-1} t = 0$. With your numbers,

$$
{{ sh.inverse3 | tex }} {{ sh.G3 | tex }} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

## What libraries do with it

**`cv2.warpAffine(src, M, size)`** takes the map from the source to the output. It inverts it, as you did, and then loops over the pixels of the output. With the flag `cv2.WARP_INVERSE_MAP`, it takes the matrix as the map from the output to the source and skips the inversion. If you pass the matrix of the wrong direction, you get no error: the picture just turns the other way and moves to another place.

**`cv2.invertAffineTransform(M)`** returns the matrix of this checkpoint, $A^{-1}$ with $-A^{-1} t$ beside it.

**Labels go forward, pixels come back.** When an augmentation warps a training image, its keypoints and the corners of its boxes are points of the source: they go through the map from the source to the output. The pixels are fetched with the map from the output to the source. A pipeline needs both matrices, and must not mix them up.

**The way back scales by $1 / \det A$.** From $A^{-1} A = I$ and the rule for a product, $\det(A^{-1}) \cdot \det A = 1$. Your block has the determinant ${{ sh.det }}$, so its inverse has ${{ sh.det_inverse }}$. A warp that enlarges a picture is computed with a map that shrinks.

## Next

The formula for the inverse divides by $ad - bc$. A later checkpoint looks at a matrix that may leave nothing to divide by.

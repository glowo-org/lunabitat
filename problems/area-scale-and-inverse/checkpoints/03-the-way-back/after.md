{%- set fwd = affine.mode == "forward" -%}
{%- set g = "M" if fwd else "N" -%}
{%- set q = "N" if fwd else "M" -%}
{%- set sh = affine.show -%}
## The last step is undone first

Your ${{ g }}$ first multiplies a point $z$ by the block $A$, then adds the shift $t$: $w = Az + t$. To get from $w$ back to $z$, take the shift off first, and undo $A$ after that:

$$
z = A^{-1}(w - t) = A^{-1} w - A^{-1} t
$$

![Your point, on the way there and on the way back ($y$ down). The step that was done last is undone first.](figure:the_way_back)

So the way back has the block $A^{-1}$ and the shift $-A^{-1} t$. For your numbers, $\det A = {{ sh.det_work }} = {{ sh.det }}$ and

$$
A^{-1} = {% if sh.det < 0 %}-{% endif %}\frac{1}{ {{ sh.det | abs }} } {{ sh.adj | tex }} = {{ sh.Ainv | tex }} \qquad -A^{-1} t = -{{ sh.Ainv | tex }} {{ sh.t | tex }} = {{ sh.tinv | tex }}
$$

$$
{{ q }} = {{ sh.inverse | tex }}
$$

{% if fwd -%}
The output pixel $w = ({{ affine.w | join(", ") }})$ reads its colour at
{%- else -%}
The keypoint at $w = ({{ affine.w | join(", ") }})$ shows in the output at
{%- endif %}

$$
z = A^{-1}(w - t) = {{ sh.Ainv | tex }} {{ sh.s | tex }} = {{ sh.z | tex }}
$$

## Not $-t$

The slip is to write $-t = ({{ sh.minus_t | join(", ") }})$ in the last column. That matrix undoes $A$ first and the shift after that, the wrong way round. One point shows it. ${{ g }}$ sends the origin to $t$, so the way back must send $t$ to the origin. ${{ q }}$ does: $A^{-1} t - A^{-1} t = 0$. The matrix with $-t$ sends it to $A^{-1} t - t = ({{ sh.back_wrong | join(", ") }})$.

To check the block, multiply it by $A$: you must get $I$. If you forgot to divide, you get ${{ sh.det }}\,I$.

## With a third row

*Order of Composition* gave such a map a third row, $(0, 0, 1)$. Then the way back is the inverse of a matrix with three rows and three columns, and its first two rows are what you wrote:

$$
\begin{bmatrix} A & t \\ 0 & 1 \end{bmatrix}^{-1} = \begin{bmatrix} A^{-1} & -A^{-1} t \\ 0 & 1 \end{bmatrix}
$$

`cv2.warpAffine(src, M, size)` takes the map from the source to the output, and inverts it as you did here. Give it the matrix of the other direction, and you get no error, only a wrong picture.

## Next

The formula for the inverse divides by $ad - bc$. Next comes a matrix for which such a number can be 0.

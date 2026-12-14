{%- set sh = open.show -%}
## A straight line in $k$

Only row {{ sh.k_row }} of $H$ holds $k$. Any face of the box can be its base, so take the other two rows for it, rows {{ sh.other_rows[0] }} and {{ sh.other_rows[1] }}. Their cross product has no $k$ in it:

$$
r_{{ sh.other_rows[0] }} \times r_{{ sh.other_rows[1] }} = {{ sh.row_b | tex }} \times {{ sh.row_c | tex }} = {{ sh.lost | tex }}
$$

Row {{ sh.k_row }} dotted with it is the determinant:

$$
\det H = {{ sh.dot_work }} = {{ sh.line }}
$$

For $k = {{ open.k0 }}$ that is ${{ sh.line_at_k0 }} = {{ sh.det0 }}$, and it is zero for $k = {{ sh.ks }}$.

The determinant depends on $k$ along a straight line. It has to: $k$ stands in one row, and that row meets the rest of the matrix in a single dot product, with a vector that holds no $k$. Every single entry of every matrix acts on the determinant in this way.

## Flat

With $k = {{ sh.ks }}$, the matrix is

$$
H = {{ sh.Hs | tex }}
$$

and row {{ sh.k_row }} lies in the plane of the other two rows. The box on the three rows has a base and no height.

## The vector that is lost

Call the cross product from above $n = ({{ sh.lost | join(", ") }})$. It is perpendicular to rows {{ sh.other_rows[0] }} and {{ sh.other_rows[1] }}, as every cross product is to its two factors. Its dot product with row {{ sh.k_row }} is the determinant, which is now 0, so it is perpendicular to that row too. A vector perpendicular to all three rows is what $Hv = 0$ asks for:

$$
{{ sh.Hs | tex }} {{ sh.lost | tex }} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
$$

{% if not sh.lost_is_v %}It is a multiple of $({{ sh.v | join(", ") }})$, so it is the same direction. {% endif %}You had this vector on your paper before you knew the value of $k$. The two rows without $k$ decide which direction gets lost, and $k$ decides only whether its own row lies down in their plane. Any two rows of the singular matrix, crossed, give a multiple of the same vector.

Two things go wrong here.

- **The row of $k$ with its old value.** Cross row {{ sh.k_row }} as it stands at the moment, with $k = {{ open.k0 }}$, with another row, and the result is perpendicular to a row that the singular matrix does not have.
- **Columns for rows.** The cross product of the first two columns of the singular matrix is $u = ({{ sh.u | join(", ") }})$, and $Hu = ({{ sh.Hu | join(", ") }})$, which is not zero. $u$ is perpendicular to the columns, so it is the transpose of $H$ that sends it to zero. $Hv$ is made of dot products with the rows.

## No way back

$H$ sends $v$ to zero, and it sends the zero vector to zero as well. That is already two vectors with one image. There are more: for any vector $x$,

$$
H(x + v) = Hx + Hv = Hx
$$

so $x$ and $x + v$ land on the same place, and so does $x$ plus any multiple of $v$. A map that led back would have to return one place to all of them at once. This is what a determinant of 0 means. The formula for the inverse fails because there is nothing to divide by, and behind the formula the map itself has thrown away a direction.

How much a matrix throws away, and what that does to the solutions of a system of equations, is the subject of another problem of this block.

<!-- page -->

## Near singular

Your estimate has $k = {{ open.k0 }}$ and the determinant ${{ sh.det0 }}$. It is ${{ sh.gap }}$ away from the value at which it collapses.

For a matrix that acts on pixels written as $(x, y, 1)$, the collapse has a face. Every multiple of such a vector stands for the same pixel, and $(0, 0, 0)$ stands for none. So the point $v$ has no image at all under the singular $H$, and the images of all other points fall on a single line of the second photo: the whole picture is pressed onto a line.

An estimate does not have to reach that value to be useless. Close to it the picture is pressed almost onto a line. The way back, which the warp loop needs, divides by a number close to zero, so its entries are huge, and a small error in a match becomes a large error in the result. A homography or an affine map comes out like this when the matches behind it are bad: wrong pairs, or points that lie almost on one line. That is why a determinant close to zero, for the size of the entries, is read as the sign of a bad estimate, and why code that fits such maps tests for it and throws the estimate away.

"For the size of the entries" matters. Multiply a whole matrix with three rows by $c$ and its determinant is multiplied by $c^3$, one factor for each edge of the box, as it was $c^2$ in checkpoint 2. And a homography is known only up to a factor: $H$ and $cH$ are the same map, yet their determinants differ by $c^3$. A later block has a measure of closeness that does not depend on that scale.

## The pivots, once more

Checkpoint 1 found that the product of the pivots is the determinant, for two rows. For three rows the argument is the same. A step of elimination slides one edge of the box on the rows along another edge. That is a shear: the volume stays. The box on the rows of a triangular matrix has the product of the diagonal as its volume.

So the product of the three pivots in *Three Matches, One Affine Map* was the determinant of its matrix $M$, whose rows were the three points as $(x_i, y_i, 1)$. The triple product says what that number is. $r_1 \times r_2$ is the line through the first two points, by *Normals, Areas and Lines Through Points*, and its dot product with the third point is zero exactly when the third point is on that line. In general $\det M$ is twice the signed area of the triangle of the three points. "The third pivot is zero when the three points are on a line" was a statement about a determinant.

`np.linalg.det` works this way. It eliminates, multiplies the pivots, and changes the sign once for every exchange of two rows. For three rows the triple product is quicker by hand. For a hundred rows nothing else is fast enough.

## What vision reads off a determinant

- **Its size, below 1**: the warp shrinks, several pixels of the source stand behind one of the output, and the source needs a blur first.
- **Its sign, negative**: the map mirrors. A "rotation" with the determinant $-1$ is not a rotation.
- **Zero, or close to it**: no way back, or none to be trusted. The estimate is bad.
- **Anything else**: there is a way back, and for a warp with a shift it is $A^{-1}$ with $-A^{-1} t$ beside it, the map that the loop over the output pixels works with.

## One line to keep

$$
\det A = \text{the factor on every area, with a sign}
$$

Negative means mirrored. Zero means no way back.

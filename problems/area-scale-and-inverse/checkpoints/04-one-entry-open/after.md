{%- set sh = open.show -%}
## A row in the plane of the other two

Only row {{ sh.k_row }} of $H$ holds $k$. Any face of the box can be its base, so take the other two rows for the base. Their cross product has no $k$ in it:

$$
n = r_{{ sh.other_rows[0] }} \times r_{{ sh.other_rows[1] }} = {{ sh.row_b | tex }} \times {{ sh.row_c | tex }} = {{ sh.lost | tex }}
$$

Row {{ sh.k_row }} dotted with $n$ is the determinant:

$$
\det H = {{ sh.dot_work }} = {{ sh.line }}
$$

For $k = {{ open.k0 }}$ that is ${{ sh.line_at_k0 }} = {{ sh.det0 }}$, and it is zero for $k = {{ sh.ks }}$. Then row {{ sh.k_row }} lies in the plane of the other two rows, and the box has no height.

![Rows {{ sh.other_rows[0] }} and {{ sh.other_rows[1] }} span a plane (gray). Row {{ sh.k_row }} stands out of it with $k = {{ open.k0 }}$ (dashed), and lies in it with $k = {{ sh.ks }}$ (green). The cross product $n$ (purple, not to scale) is perpendicular to the plane.](figure:rows_fall_flat)

## The vector that is lost

$n$ is perpendicular to its two factors, rows {{ sh.other_rows[0] }} and {{ sh.other_rows[1] }}. Its dot product with row {{ sh.k_row }} is the determinant, which is now 0, so it is perpendicular to that row too. That is exactly what $Hv = 0$ asks for:

$$
{{ sh.Hs | tex }} {{ sh.lost | tex }} = \begin{bmatrix} 0 \\ 0 \\ 0 \end{bmatrix}
$$

So $v = n$ is an answer{% if not sh.lost_is_v %}, and so is its multiple $({{ sh.v | join(", ") }})${% endif %}. Cross rows, not columns: the cross product of the first two columns is $u = ({{ sh.u | join(", ") }})$, and $Hu = ({{ sh.Hu | join(", ") }})$ is not zero.

## No way back

For any vector $x$,

$$
H(x + v) = Hx + Hv = Hx
$$

so $x$ and $x + v$ land on the same place, and no map can send that place back to both. This is what a determinant of 0 means. How much such a matrix throws away, and what that does to a system of equations, is the subject of *None, One or a Line of Them*.

An estimate does not have to be exactly singular to be useless. When its determinant is close to 0 for the size of its entries, the way back divides by almost nothing, and a small error in a match becomes a large one. Code that fits such matrices throws these estimates away.

## The product of the pivots

*Three Matches, One Affine Map* left one number without a meaning: the product of its pivots. It is the determinant. A step of elimination subtracts a multiple of one row from another. That slides one edge of the box along another edge, a shear, so the volume stays. At the end the matrix is triangular, and its determinant is the product of its diagonal:

$$
\det = \text{the product of the pivots, with its sign changed once for every exchange of two rows}
$$

The rows of that matrix were three points, written as $(x_i, y_i, 1)$. $r_1 \times r_2$ is the line through the first two (*Normals, Areas and Lines Through Points*), and its dot product with the third is 0 exactly when the third point is on that line. So the matrix is singular exactly when the three points are on one line.

One number told you all of this: how much a map multiplies areas or volumes, whether it mirrors, and, when it is 0, that there is no way back.

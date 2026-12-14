## The last step on the left

Write $R$ for the rotation in its dress of three rows and three columns as well. The first step to act is the shift by $-c$, so it stands on the right, next to the point, and the last step stands on the left:

$$
M = T(c)\,R\,T(-c) = {{ about.show.Tc | tex }} {{ about.show.R3 | tex }} {{ about.show.Tmc | tex }}
$$

Multiply from the right. The first two steps together are

$$
R\,T(-c) = {{ about.show.RTmc | tex }}
$$

The rotation block is $R$, and the last column is $-Rc = ({{ about.show.minus_Rc | join(", ") }})$, not $-c = ({{ about.show.minus_c | join(", ") }})$: the rotation came after the shift, so it turned the shift along with everything else. The third step adds $c$ to that column:

$$
M = {{ about.show.M | tex }} \qquad \text{with the last column} \quad c - Rc = ({{ about.c | join(", ") }}) - ({{ about.show.Rc | join(", ") }}) = ({{ about.show.t | join(", ") }})
$$

Three matrices have left one rotation block, untouched, and one column. In blocks, with $R$ standing for four entries and $c - Rc$ for two:

$$
M = \begin{bmatrix} R & c - Rc \\ 0 & 1 \end{bmatrix}
$$

It sends a point $q$ to $Rq + c - Rc$, which is $R(q - c) + c$: the three steps, read off again. And it sends the centre to $Rc + c - Rc = c$. The centre stays where it is, as it must when everything turns about it, and that is the test to run on any matrix that claims to turn about a point.

## The same three matrices the other way round

Write the factors in the order in which the steps are spoken and you get

$$
T(-c)\,R\,T(c) = {{ about.show.M_swapped | tex }}
$$

The block is the same and the column is the opposite one, $Rc - c$. This matrix shifts by $+c$ first and by $-c$ last. It is a turn as well, about the point $-c = ({{ about.show.minus_c | join(", ") }})$, which is outside the image. It sends the centre of your image to $2Rc - c = ({{ about.show.centre_goes | join(", ") }})$.

Two more matrices come up at this point, and the same test rejects both. $R$ with a last column of zeros comes from striking the two shifts out against each other. They would cancel with nothing between them, since $T(c)\,T(-c)$ is the identity, but $R$ stands between them, and $R\,T(-c)$ is not $T(-c)\,R$. And $R$ with $c$ itself in the last column is $T(c)\,R$: a turn about the origin, then a shift by $c$, without the first step.

<!-- page -->

## The matrix OpenCV hands you

`cv2.getRotationMatrix2D(center, angle, scale)` returns the first two rows of exactly this matrix, for `cv2.warpAffine` to use. The row $(0, 0, 1)$ is left out because it never changes. *Affine Warp* is built on such a matrix with two rows and three columns. With $\alpha = \cos(\text{angle})$ and $\beta = \sin(\text{angle})$, and a scale of 1, OpenCV documents its result as

$$
\begin{bmatrix} \alpha & \beta & (1 - \alpha)\,c_x - \beta\,c_y \\ -\beta & \alpha & \beta\,c_x + (1 - \alpha)\,c_y \end{bmatrix}
$$

The last column looks like a formula to learn by heart. It is $c - Rc$, written out for the rotation block $R$ that stands next to it:

$$
\begin{bmatrix} c_x \\ c_y \end{bmatrix} - \begin{bmatrix} \alpha & \beta \\ -\beta & \alpha \end{bmatrix} \begin{bmatrix} c_x \\ c_y \end{bmatrix} = \begin{bmatrix} (1 - \alpha)\,c_x - \beta\,c_y \\ \beta\,c_x + (1 - \alpha)\,c_y \end{bmatrix}
$$

The minus sign of the block sits on the lower sine, not on the upper one as on squared paper. OpenCV counts its angle counter-clockwise as you look at the image, and in an image $y$ runs down: *Rotation, Scale, Shear, Mirror* went through what that does to a rotation matrix.

A scale other than 1 multiplies $\alpha$ and $\beta$, and nothing else changes. That is a uniform zoom about the centre, and checkpoint 1 said why nobody has to ask whether it comes before or after the turn.

## Every turn about a point is a turn and a shift

Read $M$ once more, as a product of two matrices only:

$$
M = T(c - Rc)\,R
$$

A turn about the centre is a turn about the origin followed by one shift. Any matrix made of a rotation block $R$ and a column $t$ works like this: it turns, then it shifts. What is special about a turn about $c$ is only the column that goes with it.

## Next

Matrices of this shape, a rotation block and a column, are how vision writes down where a camera is. Cameras live in space, and there are usually several of them in a row.

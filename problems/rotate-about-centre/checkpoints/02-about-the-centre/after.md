## The last step on the left

Write $R$ for the rotation with three rows and three columns too. The first step to act is the shift by $-c$, so it stands on the right, next to the point. The last step stands on the left:

$$
M = T(c)\,R\,T(-c) = {{ about.show.Tc | tex }} {{ about.show.R3 | tex }} {{ about.show.Tmc | tex }}
$$

![Your image through the three steps. In the last picture it has turned about its centre $c$, which is back in its place.](figure:your_steps)

Multiply from the right. The first two steps together give

$$
R\,T(-c) = {{ about.show.RTmc | tex }}
$$

Look at the last column. It is $-Rc = ({{ about.show.minus_Rc | join(", ") }})$, not $-c = ({{ about.show.minus_c | join(", ") }})$. The rotation came after the shift, so it turned the shift along with everything else. The third step adds $c$ to that column:

$$
M = {{ about.show.M | tex }} \qquad \text{with the last column} \quad c - Rc = ({{ about.c | join(", ") }}) - ({{ about.show.Rc | join(", ") }}) = ({{ about.show.t | join(", ") }})
$$

After the three products, what is left is the rotation block, unchanged, and one new column. In blocks, where $R$ stands for four entries and $c - Rc$ for two:

$$
M = \begin{bmatrix} R & c - Rc \\ 0 & 1 \end{bmatrix}
$$

It sends a point $q$ to $Rq + c - Rc$, which is $R(q - c) + c$: the three steps again. And it sends the centre to $Rc + c - Rc = c$. The centre stays where it is, as it must when everything turns about it. That is the test to run on any matrix that claims to turn about a point.

## The same three matrices the other way round

If you write the factors in the order in which the steps are spoken, you get

$$
T(-c)\,R\,T(c) = {{ about.show.M_swapped | tex }}
$$

The block is the same, and the column is the opposite one, $Rc - c$. This matrix shifts by $+c$ first and by $-c$ last. It is a turn as well, but about the point $-c = ({{ about.show.minus_c | join(", ") }})$, outside the image. It sends the centre of your image to $2Rc - c = ({{ about.show.centre_goes | join(", ") }})$.

![Left: your $M$, which keeps the centre in place. Right: the factors the other way round, a turn about $-c$ that carries the image away (red).](figure:two_products)

Two more wrong matrices come up here, and the same test rejects both.

- $R$ with zeros in the last column comes from cancelling the two shifts against each other. Next to each other they would cancel, since $T(c)\,T(-c)$ is the identity. But $R$ stands between them, and $R\,T(-c)$ is not $T(-c)\,R$.
- $R$ with $c$ itself in the last column is $T(c)\,R$: a turn about the origin, then a shift by $c$, without the first step.

<!-- page -->

## The matrix OpenCV gives you

`cv2.getRotationMatrix2D(center, angle, scale)` returns the first two rows of exactly this matrix, for `cv2.warpAffine` to use. It leaves out the row $(0, 0, 1)$, because that row never changes. *Affine Warp* is built on such a matrix with two rows and three columns. With $\alpha = \cos(\text{angle})$, $\beta = \sin(\text{angle})$ and a scale of 1, OpenCV documents its result as

$$
\begin{bmatrix} \alpha & \beta & (1 - \alpha)\,c_x - \beta\,c_y \\ -\beta & \alpha & \beta\,c_x + (1 - \alpha)\,c_y \end{bmatrix}
$$

The last column looks like a formula to learn by heart. It is only $c - Rc$, written out for the rotation block next to it:

$$
\begin{bmatrix} c_x \\ c_y \end{bmatrix} - \begin{bmatrix} \alpha & \beta \\ -\beta & \alpha \end{bmatrix} \begin{bmatrix} c_x \\ c_y \end{bmatrix} = \begin{bmatrix} (1 - \alpha)\,c_x - \beta\,c_y \\ \beta\,c_x + (1 - \alpha)\,c_y \end{bmatrix}
$$

Notice that the minus sign of the block is on the lower sine, not on the upper one as on squared paper. OpenCV counts its angle counter-clockwise as you look at the image, and in an image $y$ points down. *Rotation, Scale, Shear, Mirror* showed what that does to a rotation matrix.

A scale other than 1 multiplies $\alpha$ and $\beta$, and nothing else changes. That is a uniform zoom about the centre, and checkpoint 1 showed why it does not matter whether it comes before or after the turn.

## Every turn about a point is a turn, then a shift

Read $M$ once more, as a product of only two matrices:

$$
M = T(c - Rc)\,R
$$

![Your $M$ as two steps: a turn about the corner (faint), then one shift by $c - Rc$, which takes the turned centre $Rc$ back to $c$.](figure:turn_then_shift)

So a turn about the centre is a turn about the origin, followed by one shift. Every matrix made of a rotation block $R$ and a column $t$ works like this: it turns, then it shifts. A turn about $c$ is special only in the column that comes with it.

## Next

Matrices of this shape, a rotation block and a column, are how vision writes down where a camera is. Cameras live in space, and there are often several of them in a row.

## Out of camera 1, into camera 2

Lead the point back out of camera 1. That is checkpoint 2 once more: take the translation off, then undo the rotation with its transpose.

$$
X = R_1^\top (X_1 - t_1)
$$

Then put it into camera 2:

$$
X_2 = R_2\,X + t_2 = R_2 R_1^\top (X_1 - t_1) + t_2
$$

Compare with $X_2 = R_{12}\,X_1 + t_{12}$:

$$
R_{12} = R_2\,R_1^\top \qquad t_{12} = t_2 - R_{12}\,t_1
$$

Read the product from the right, as always: $R_1^\top$ stands next to the point and acts first, out of camera 1. Then $R_2$ leads into camera 2.

{% if pair.aligned == 1 %}Your $R_1$ only moves coordinates and changes signs, and so does its transpose:

$$
R_1^\top = {{ k3.R1t }}
$$

Multiplying $R_2$ by it on the right moves the **columns** of $R_2$ to other places and changes the signs of some. There is nothing to add up:{% else %}Your $R_2$ only moves coordinates and changes signs. First transpose $R_1$:

$$
R_1^\top = {{ k3.R1t }}
$$

Multiplying it by $R_2$ on the left moves its **rows** to other places and changes the signs of some. There is nothing to add up:{% endif %}

$$
R_{12} = \frac{1}{ {{ pair.den }} } {{ k3.N12 | tex }}
$$

## The point

Take the translation of camera 1 off, and apply $R_{12}$:

$$
X_1 - t_1 = {{ k3.shifted | tex }}
$$

$$
\begin{aligned} {{ k3.N12_work[0] }} \\ {{ k3.N12_work[1] }} \\ {{ k3.N12_work[2] }} \end{aligned}
$$

$$
R_{12}\,(X_1 - t_1) = {{ k3.turned | tex }} \qquad X_2 = {{ k3.turned | tex }} + {{ pair.t2 | tex }} = {{ k3.X2 | tex }}
$$

On the way, the body coordinates of $P$ were $X = R_1^\top (X_1 - t_1) = ({{ k3.W | join(", ") }})$.

![The same scene in the coordinates of camera 1. Camera 1 is at the origin and looks along $z_1$. The purple line joins the two cameras.](figure:seen_from_one)

## The translation between the cameras

For one point the route through $X_1 - t_1$ is the shortest. For a whole depth image you would compute the pose once:

$$
t_{12} = t_2 - R_{12}\,t_1 = {{ k3.t12 | tex }}
$$

and then $X_2 = R_{12}\,X_1 + t_{12}$ for every point. Check it on $P$: $R_{12}\,X_1 = ({{ k3.R12X1 | join(", ") }})$, and adding $t_{12}$ gives $({{ k3.X2 | join(", ") }})$ again.

As in checkpoint 2, $t_{12}$ is the origin of the old frame seen from the new one: it is where camera 1 stands, in the coordinates of camera 2. Its length is the distance between the two cameras, the purple line. Stereo calls it the **baseline**.

<!-- page -->

## Still a rotation

$R_{12}$ is a product of two orthogonal matrices. Test it:

$$
R_{12}^\top R_{12} = (R_2 R_1^\top)^\top (R_2 R_1^\top) = R_1 R_2^\top R_2 R_1^\top = R_1 R_1^\top = I
$$

The transpose of a product turns the order round (*Points as Rows*), and then the middle pair cancels, and the outer pair after it. So a product of orthogonal matrices is orthogonal. You can see it in your numbers. The first column of $R_{12}$ has length 1: ${{ k3.column }}$, which is ${{ pair.den }}^2$. And the first two columns stand at a right angle: ${{ k3.columns_dot }}$.

Lengths are kept all along the way. $X_1 - t_1$, $X$ and $X_2 - t_2$ are the same arrow, from the body's origin to $P$, written in three frames. Its squared length is ${{ k3.from_origin[0] }}$ in camera 1 and ${{ k3.from_origin[1] }}$ in camera 2.

## Three ways to get it wrong

**The transpose forgotten.** With $R_2 R_1$ the point is turned by camera 1's rotation a second time, where that rotation has to be undone:

$$
R_2 R_1 = \frac{1}{ {{ pair.den }} } {{ k3.not_transposed | tex }}
$$

**The wrong order.** $R_1^\top R_2$ has the right two matrices:

$$
R_1^\top R_2 = \frac{1}{ {{ pair.den }} } {{ k3.swapped | tex }}
$$

But the matrix next to the point acts first, and the point is in camera 1. So $R_1^\top$ must stand on the right.

**The translations subtracted as they are.** $R_{12}\,X_1 + t_2 - t_1$ gives $({{ k3.plain | join(", ") }})$. But $t_1$ is written along the axes of camera 1 and $t_2$ along the axes of camera 2. Before they can meet, $t_1$ has to be turned into camera 2: that is the $R_{12}\,t_1$ in $t_{12}$.

All three give numbers that look reasonable. The test of the last section cannot catch the first two, since every product of rotations is a rotation, and the third has the right rotation. What catches them is a point that you can follow by hand, as you did here.

## Next

Orthonormal bases are not only for cameras. The last checkpoint uses one on a patch of pixels.

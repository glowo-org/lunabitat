## Out of camera 1, into camera 2

You know the poses that lead from the body into each camera. So go through the body: undo the first pose, as in checkpoint 2, then apply the second.

$$
X = R_1^\top (X_1 - t_1) = {{ k3.W | tex }} \qquad X_2 = R_2\,X + t_2 = {{ k3.X2 | tex }}
$$

Put the first formula into the second, and the body is gone:

$$
X_2 = R_2 R_1^\top (X_1 - t_1) + t_2
$$

The rotation in front of $X_1$ is $R_{12}$:

$$
R_{12} = R_2\,R_1^\top = {{ k3.R2 }} {{ k3.R1t }} = \frac{1}{ {{ pair.den }} } {{ k3.N12 | tex }}
$$

Read the product from the right: $R_1^\top$ stands next to the point and leads out of camera 1, then $R_2$ leads into camera 2.

![The same scene in the coordinates of camera 1, without the body. The purple line joins the two cameras.](figure:seen_from_one)

What is left over is the translation, $t_{12} = t_2 - R_{12}\,t_1 = ({{ k3.t12 | join(", ") }})$. It is not $t_2 - t_1$: the two are counted along the axes of different cameras, so $t_1$ has to be turned into camera 2 first.

## The transpose forgotten

$$
R_2\,R_1 = \frac{1}{ {{ pair.den }} } {{ k3.not_transposed | tex }}
$$

This turns the point by the rotation of camera 1 a second time, where that rotation has to be undone. A product of rotations is always a rotation, so the test $Q^\top Q = I$ does not catch the slip. A point that you follow by hand, like $P$, does.

## Next

Orthonormal bases are not only for cameras. The last checkpoint uses one on a patch of pixels.

## The same two steps, on pixels

The mean of your {{ bn }} pixels is ${{ sh.bmean }}$: the **centroid** of the blob. Subtract it from every pixel, and multiply:

$$
X^\top X = {{ sh.bS | tex }}
$$

## No need to divide

The covariance matrix is this matrix divided by ${{ bn }}$. But dividing a matrix by a number turns none of its eigenvectors, and it divides all its eigenvalues by the same number, so their ratio stays. The long axis and the ratio can be read from any multiple of $C$.{% if sh.bk != 1 %} Take ${{ sh.bk }}\,X^\top X$, which has no fractions:{% else %} Take $X^\top X$ itself:{% endif %}

$$
{{ sh.bT | tex }}: \quad {{ sh.bpoly }} = {{ sh.bfactored }}
$$

The eigenvector of ${{ sh.bl1 }}$ is the long axis, and the two eigenvalues give the ratio:

$$
\text{long axis } {{ bdir | tex }} \qquad \frac{\lambda_1}{\lambda_2} = \frac{ {{ sh.bl1 }} }{ {{ sh.bl2 }} }{{ sh.bratio_more }}
$$

![Your blob with its centroid (green), its long axis (blue) and the ellipse of its pixels. The ellipse is drawn from $C$, which does need the division.](figure:blob_axes)

## The formula for the angle

The three numbers of $X^\top X$ are three of the **central moments** of the blob (sums, not the mean $\mu$): $\mu_{20}$ and $\mu_{02}$ on the diagonal, and $\mu_{11}$ beside it. *Blob Centroid and Orientation* gets the angle of the long axis from them:

$$
\theta = \tfrac12 \operatorname{atan2}(2\mu_{11},\ \mu_{20} - \mu_{02})
$$

This is the angle of the eigenvector. Along the direction $(\cos\theta, \sin\theta)$ the form of $X^\top X$ is

$$
\tfrac12(\mu_{20} + \mu_{02}) + \tfrac12\big[(\mu_{20} - \mu_{02})\cos 2\theta + 2\mu_{11}\sin 2\theta\big]
$$

The bracket is the dot product of $(\mu_{20} - \mu_{02},\ 2\mu_{11})$ with the unit vector at the angle $2\theta$. It is largest when both point the same way, and `atan2` gives that angle. For your blob, ${{ sh.atan }} = {{ sh.theta }}°$, the angle of $({{ bdir | join(', ') }})$.

## Rows first

`np.nonzero(mask)` returns the rows first: $y$, then $x$. Whoever takes them as $x$, then $y$, mirrors the blob, and gets the long axis $({{ sh.bswap | join(', ') }})$.

## What comes next

You can now sum up a cloud in its mean and its covariance matrix, and read from the matrix how wide the cloud is in any direction, and which way it lies. The direction of the largest variance has a name: the [principal direction](concept:principal-direction) of the cloud. *Fewer Numbers per Point* uses it to keep fewer numbers for every point.

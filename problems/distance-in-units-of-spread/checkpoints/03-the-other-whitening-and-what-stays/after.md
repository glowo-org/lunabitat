## Another whitening, the same distance

Put $q_1$ and $q_2$ into the columns of a matrix $Q$. Then $Q^\top$ takes the two coordinates of a step, and the diagonal matrix $\Lambda^{-1/2}$, with $1/\sqrt{\lambda_1}$ and $1/\sqrt{\lambda_2}$, divides them. For your ${{ which }} - \mu = ({{ sh.off }})$:

$$
u = \Lambda^{-1/2} Q^\top ({{ which }} - \mu) = {{ sh.u_steps }} = {{ sh.u }}
$$

$$
\lVert u \rVert^2 = {{ sh.u_len }} = {{ sh.m2 }}
$$

That is the squared distance of ${{ which }}$ once more, as in checkpoints 1 and 2. It has to be. Your first whitening was $W = Q \Lambda^{-1/2} Q^\top$, so $Q^\top W = \Lambda^{-1/2} Q^\top$: the second whitening is the first one, turned by $Q^\top$. A turn changes no length.

![Left: ZCA whitening. The axes of the cloud (green arrows) keep the directions that they have in the image. Right: PCA whitening. The same axes lie along the axes of the picture. Both clouds are round, and each detection is as far from the centre as in the other picture.](figure:two_whitenings)

Turn the round cloud by any angle, and you have one more whitening. There are many whitenings, and one distance.

## Another image, the same distance

The zoom multiplies every step from the mean by ${{ sh.k }}$. A variance is a mean of squared steps, so it takes the factor twice:

$$
\mu' = {{ sh.k }}\,\mu = {{ sh.mu2 }} \qquad C' = {{ sh.k2 }}\,C = {{ sh.C2 }} \qquad C'^{-1} = {{ sh.inv2_factor }}\,C^{-1}
$$

$$
g - \mu' = {{ sh.off_g }} \qquad d_M(g)^2 = {{ sh.sum_g }} = {{ sh.m2_g }}
$$

There is a shorter way: zoom $g$ back. Write $k = {{ sh.k }}$ for the factor of the zoom. Then $g$ comes from $g_0 = g / k = ({{ sh.back }})$ in the old image, a step of $d = ({{ sh.off_back }})$ from $\mu$. With the old $C$, this step gives the same number, because $k$ cancels:

$$
(k\,d)^\top (k^2 C)^{-1} (k\,d) = d^\top C^{-1} d
$$

![The track and the new detection before the zoom (left) and after it (right), with the ellipse blown up until it passes through the detection. The two pictures are the same; only the numbers along the edges differ.](figure:same_picture)

In pixels, the new detection was ${{ sh.px_before }}$ from the predicted position before the zoom, and it is ${{ sh.px_after }}$ after it. In sigmas it is ${{ sh.sig_g }}$ both times. So the gate $d_M^2 < {{ sh.gate }}$ needs no change when the camera zooms: with ${{ sh.m2_g_dec }}$, $g$ {{ sh.g_passes }} in both images.

## Why both are one rule

Every map $p' = Sp$ with an invertible matrix $S$ changes the covariance to $S C S^\top$, and $S$ cancels in the same way. The zoom is $S = kI$. A whitening is an $S$ that makes $S C S^\top = I$, and there the distance is the plain one.

## The slip

The slip is to multiply $C$ by ${{ sh.k }}$ only once, or to keep the old $C$ for the new image. For your $g$ these give ${{ sh.slip_once }}$ and ${{ sh.slip_old }}$ in place of ${{ sh.m2_g_dec }}$.

## What comes next

You can now measure a distance in the units of a cloud, in two ways, and you know that it does not depend on the picture you measure in. This was the last practice problem of the block by hand. *Eigen-Patches* is the one to practise next: it finds the axes of a cloud of whole image patches, in code.

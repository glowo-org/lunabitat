## Make the cluster round, then measure

From checkpoint 2, your cluster has the standard deviation $\sqrt{\lambda_1} = {{ sh.s1 }}$ along $q_1$ and $\sqrt{\lambda_2} = {{ sh.s2 }}$ along $q_2$. To make it round, $W$ divides a step along $q_1$ by ${{ sh.s1 }}$, and a step along $q_2$ by ${{ sh.s2 }}$:

$$
W = \frac{1}{ {{ sh.s1 }} }\, q_1 q_1^\top + \frac{1}{ {{ sh.s2 }} }\, q_2 q_2^\top = {{ sh.w1 }} {{ sh.T1 }} + {{ sh.w2 }} {{ sh.T2 }} = {{ sh.W }}
$$

After whitening, the ellipse of the cluster is the circle of radius 1, and an ellipse with half-axes $k$ times as long is the circle of radius $k$. So the Mahalanobis distance of $p$ is the plain length of $z = W(p - \mu)$:

$$
z_g = W {{ sh.g.off }} = {{ sh.g.z }} \qquad d_M(g)^2 = \lVert z_g \rVert^2 = {{ sh.g.m2 }}
$$

$$
z_h = W {{ sh.h.off }} = {{ sh.h.z }} \qquad d_M(h)^2 = \lVert z_h \rVert^2 = {{ sh.h.m2 }}
$$

![Left: your cluster with its ellipse, and the same ellipse grown until $d_M^2 = {{ sh.limit }}$ (dashed). Right: the same picture after whitening, where the ellipse is the circle of radius 1.](figure:in_sigmas)

In the chroma plane, $g$ is nearer to the mean than $h$: ${{ sh.g.plain }}$ units against ${{ sh.h.plain }}$. Measured by the cluster, it is the other way round. The step from $\mu$ to $g$ goes more across the cluster than along it, and across the cluster the colour of the object changes less: $g$ is ${{ sh.g.sigmas }}$ standard deviations away. The step to $h$ goes more along the cluster, where the colour changes more: $h$ is only ${{ sh.h.sigmas }}$ standard deviations away.

A common rule takes a pixel for the object when $d_M^2 < {{ sh.limit }}$. If the colours of the object have the bell shape of a Gaussian, and $\mu$ and $C$ come from many samples, 95 of 100 of its pixels pass. Five or six samples give only a rough $\mu$ and $C$, and then fewer pass. Your $h$ passes with ${{ sh.h.m2_dec }}$, and your $g$ does not with ${{ sh.g.m2_dec }}$.

The slip here is to stop at $C^{-1}$ and to type it for $W$. It divides a step by the variance, not by the standard deviation: by ${{ sh.l1 }}$ along $q_1$ and by ${{ sh.l2 }}$ along $q_2$. The samples would then have the standard deviation $\tfrac{1}{ {{ sh.s1 }} }$ along $q_1$ and $\tfrac{1}{ {{ sh.s2 }} }$ along $q_2$, so the cluster would not be round: it would be wide where it was narrow. But $C^{-1} = W\,W$ does give the distance without $W$: $d_M(p)^2 = (p - \mu)^\top C^{-1} (p - \mu)$.

If this checkpoint was harder than it should be, the practice problem for it is *Distance in Units of Spread*.

## The last block

With this gate accepted, the block *Covariance and principal components* is behind you. It is the last of the eight blocks of the linear-algebra track.

You can now put a cloud of points into a mean and a covariance matrix, find the directions along which it spreads most and least, and measure a distance by the cloud itself. Two computer-vision problems use the first two. *Robust Line Fitting* first finds the points that lie close to one line, then lays the line through their mean along their first principal direction. *Blob Centroid and Orientation* finds the long axis of a shape from three sums over its pixels: the entries of their covariance matrix, before the division by $N$.

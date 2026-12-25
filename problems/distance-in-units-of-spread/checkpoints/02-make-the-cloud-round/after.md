## Divide along each axis

The axes of the cloud are the eigenvectors of $C$. Along the eigenvector of $\lambda$, the standard deviation is $\sqrt{\lambda}$, as in *The Shape of a Cloud*. To make it 1, divide every step along that axis by $\sqrt{\lambda}$. So $W$ has the same eigenvectors as $C$, and the eigenvalue $1/\sqrt{\lambda}$ where $C$ has $\lambda$.

Your $C$ has $\det(C - \lambda I) = {{ sh.poly }} = {{ sh.factored }}$:

$$
\lambda_1 = {{ sh.lam1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.lam2 }}, \ q_2 = {{ sh.q2 }}
$$

Your cloud has the standard deviation ${{ s1 }}$ along $q_1$ and ${{ s2 }}$ along $q_2$. $C$ is the sum of two layers, $\lambda_1 q_1 q_1^\top + \lambda_2 q_2 q_2^\top$, as in *Two Stretches at Right Angles*. $W$ is made in the same way, with the new eigenvalues:

$$
W = {{ sh.W_eigen }} = {{ sh.layers }} = {{ sh.W }}
$$

The first layer divides the part of a step along $q_1$ by ${{ s1 }}$. The second {% if s2 == 1 %}leaves the part along $q_2$ as it is: the standard deviation there is 1 already{% else %}divides the part along $q_2$ by ${{ s2 }}${% endif %}. Nothing is turned: the axes of the cloud keep their directions.

$$
z_a = W(a - \mu) = {{ sh.z_a }} \qquad z_b = W(b - \mu) = {{ sh.z_b }}
$$

![Left: the image, with the ellipse of your cloud and the same ellipse twice as large. Right: every position moved to $z = W(p - \mu)$. The cloud is round, and the two ellipses are the circles of radius 1 and 2. The dashed curve is the gate in both pictures.](figure:whitened)

## The plain ruler now counts sigmas

$$
\lVert z_a \rVert^2 = {{ sh.len_a }} = {{ sh.m2_a }} \qquad \lVert z_b \rVert^2 = {{ sh.len_b }} = {{ sh.m2_b }}
$$

These are your two answers of checkpoint 1. The reason takes one line. $W$ is symmetric, and $W W$ has the eigenvalues $1 / \lambda$ on the eigenvectors of $C$, so it is $C^{-1}$:

$$
\lVert z \rVert^2 = z^\top z = (p - \mu)^\top W^\top W (p - \mu) = (p - \mu)^\top C^{-1} (p - \mu)
$$

So the Mahalanobis distance is the plain distance, measured after the cloud is made round.

## The slip

$C^{-1}$ looks like the matrix that divides by the spread. But it divides by $\lambda$, the variance, and that is the spread squared: it divides twice. A cloud moved by $C^{-1}$ is not round. Your cloud, ${{ sh.ratio }}$ times as long along $q_1$ as along $q_2$, would come out that much longer along $q_2$. The root in $C^{-1/2}$ divides by the spread once, and the cloud comes out round.

## Next

$W$ is not the only matrix that makes your cloud round. Turn a round cloud, and it is still round.

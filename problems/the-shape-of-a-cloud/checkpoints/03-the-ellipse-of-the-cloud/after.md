## The eigenvectors of $C$ are the axes of the cloud

The variance along $d$ is the quadratic form $d^\top C\, d$. *Bowl, Trough or Saddle* found where such a form is largest and smallest over the vectors of length 1: along the unit eigenvectors of the matrix, and there it equals the eigenvalues. Your $C$ has $\det(C - \lambda I) = {{ sh.poly }} = {{ sh.factored }}$:

$$
\lambda_1 = {{ lam1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ lam2 }}, \ q_2 = {{ sh.q2 }}
$$

So your cloud is widest along $q_1$, with the variance ${{ lam1 }}$, and narrowest along $q_2$, at a right angle to it, with the variance ${{ lam2 }}$. The half-axes are the two standard deviations:

$$
\sqrt{\lambda_1} = {{ sh.half1 }}{% if sh.half1_dec %} \approx {{ sh.half1_dec }}{% endif %} \qquad \sqrt{\lambda_2} = {{ sh.half2 }}{% if sh.half2_dec %} \approx {{ sh.half2_dec }}{% endif %} \quad \text{pixels}
$$

![The ellipse of your cloud (green) around the mean. The long half-axis (blue) lies along $q_1$ and the short one (orange) along $q_2$. The ellipse marks one standard deviation, not the edge of the cloud: most of your keypoints, or all of them, lie outside it.](figure:cloud_ellipse)

## Long axis, large eigenvalue

In *Bowl, Trough or Saddle* the long axis of the ellipse $d^\top M\, d = k$ went with the **small** eigenvalue. Here it goes with the **large** one. The two matrices measure different things. There $M$ measured an error: a large eigenvalue was a steep side, and the error reached $k$ after a short way. Here $C$ measures a spread: a large eigenvalue is a wide cloud.

The old rule, $\sqrt{1/\lambda}$, would give the half-axes ${{ sh.inv2 }}$ and ${{ sh.inv1 }}$ pixels: a tiny ellipse in a cloud that is ${{ sh.span }}$ pixels across. It is the rule for the matrix that stands in the equation of the ellipse, and here that is not $C$ but its inverse. $C^{-1}$ has the same eigenvectors, with the eigenvalues $1/\lambda_1$ and $1/\lambda_2$. A point $p$ of the image is on the ellipse when

$$
(p - \mu)^\top C^{-1} (p - \mu) = 1
$$

and its long axis goes with the small eigenvalue of $C^{-1}$, which is $1/\lambda_1$.

## Next

A tracker draws such an ellipse around the place where it expects its target in the next frame. Its cloud is made of the places where the target may be. A cloud can also be made of pixels, and that is the next one.

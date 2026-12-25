## The eigenvector of the largest eigenvalue

$$
\mu = {{ cloud.mean | tex }} \qquad X = {{ cloud.X | tex }} \qquad C = \frac{1}{ {{ cloud.n }} } X^\top X = {{ cloud.C | tex }}
$$

*The Shape of a Cloud* found where the variance of a cloud is largest: along the unit eigenvector of $C$ for its largest eigenvalue, and the variance there is that eigenvalue. Your $C$ has

$$
\det(C - \lambda I) = \lambda^2 - {{ one.tr }}\lambda + {{ one.det }} = (\lambda - {{ cloud.lam1 }})(\lambda - {{ cloud.lam2 }})
$$

so its eigenvalues and unit eigenvectors are

$$
\lambda_1 = {{ cloud.lam1 }}, \ q_1 = {{ one.q1 }} \qquad\qquad \lambda_2 = {{ cloud.lam2 }}, \ q_2 = {{ one.q2 }}
$$

![Your pixels, their mean $\mu$ and the two eigenvectors. Each arrow is one standard deviation of the cloud long.](figure:principal_axes)

The other eigenvector, $q_2$, is the **second principal direction**. It stands at a right angle to $q_1$, and along it the variance is smallest.

## The share

The total variance is the sum of the diagonal of $C$: ${{ cloud.C[0][0] }} + {{ cloud.C[1][1] }} = {{ one.total }}$. The two eigenvalues add up to the same number, ${{ cloud.lam1 }} + {{ cloud.lam2 }} = {{ one.total }}$. This is always so: the sum of the diagonal of a matrix, its **trace**, is the sum of its eigenvalues, as in *Directions That Stay*. So the total variance does not depend on the axes that measure it, and

$$
\text{share of } q_1 = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{ {{ cloud.lam1 }} }{ {{ one.total }} }{% if one.share_reduced %} = {{ one.share }}{% endif %} \approx {{ one.percent }}\%
$$

The axis ${{ one.axis }}$ alone holds ${{ one.axis_var }}$ of the ${{ one.total }}$, about ${{ one.axis_percent }}\%$. No direction holds more than $q_1$.

## The slip: a table that is not centred

Skip the centring, and the matrix is

$$
\frac{1}{ {{ cloud.n }} } P^\top P = {{ one.R | tex }}
$$

Its first unit eigenvector is about ${{ one.raw }}$, and yours is $q_1 \approx {{ one.q1_dec }}$. The wrong one seems to hold ${{ one.raw_percent }}\%$.

![The dashed arrow is the first eigenvector of the table that was not centred. It starts at the grey and points at your cloud. The line through your pixels runs along $q_1$.](figure:towards_the_mean)

Without the centring every pixel is measured from the grey at $(0, 0)$, and from there the largest thing about your cloud is how far away it is. The dashed arrow says which colour the object has. It does not say how that colour changes from pixel to pixel.

## Next

Your pixels differ most along $q_1$. So keep one number for each pixel: how far along $q_1$ it lies.

## Drop the direction that says least

A plane keeps two numbers of every point, its place in the plane, and drops the third: how far the point is from the plane. That is checkpoint 2 with one more direction. The best plane keeps the two principal directions with the larger variances, and what it loses is the variance along the third. So its normal is the eigenvector of $C$ for the **smallest** eigenvalue. *Lines That Almost Meet* took the normal of its line in the same way.

The best plane also passes through the mean. For a fixed $n$, the mean squared distance of the six numbers $n \cdot p$ from $d$ is smallest when $d$ is their mean, and that is $n \cdot \mu$.

The third eigenvector stands at a right angle to $u$ and to $w$. The [cross product](concept:cross-product) gives such a vector, as in *Two Stretches at Right Angles*:

$$
u \times w = {{ four.cross | tex }} = {{ four.common_signed }} {{ four.normal | tex }}
$$

Multiply by six times $C$ to find its eigenvalue:

$$
{{ plane.S | tex }} {{ four.normal | tex }} = {{ four.Sn | tex }} = {{ four.six }} {{ four.normal | tex }}, \qquad \lambda_3 = \frac{ {{ four.six }} }{6} = {{ four.lam3 }}
$$

The unit normal with a positive last entry is $n = {{ four.unit }}$. The plane passes through the mean $\mu = ({{ four.mean | join(', ') }})$, so

$$
d = n \cdot \mu = \tfrac{1}{ {{ plane.den }} }\,({{ four.terms }}) = {{ four.d }}
$$

The mean squared distance is the variance that was dropped, $\lambda_3$:

$$
\text{root mean square distance} = \sqrt{\lambda_3} = {{ four.rms }} \approx {{ four.rms_dec }} \text{ cm}
$$

![The plane of best fit (green) through the mean $\mu$, with its unit normal $n$ drawn three times as long. Each purple segment is the distance of a point from the plane. Where you see none, the point is less than half a centimetre away. A hollow point lies behind the plane, on the side that $n$ points away from.](figure:fitted_plane)

Check it on the points. The distance of a point $p$ from the plane, with a sign, is its score along the normal, $n \cdot (p - \mu)$. For your six points the scores are ${{ four.dist }}$, and the mean of their squares is ${{ four.lam3 }}$.

Programs that work with depth cameras give every point of a surface its normal in this way: from the covariance matrix of the points around it.

## The slip

`np.linalg.eigh` lists the eigenvalues from small to large. So the normal of the plane is the **first** column that it returns, and the first principal direction is the **last**. Whoever takes the first principal direction for the normal gets a plane that cuts through the board at a right angle, with ${{ four.big }}$ along its normal. Your points are about ${{ four.big_rms }}$ cm from that plane, and not ${{ four.rms_dec }}$.

## What comes next

You can now turn the axes of a cloud to the directions along which it spreads, keep the first few, and say how much variance the others held: their eigenvalues.

One thing is still missing. A step of 1 along $q_1$ and a step of 1 along the last direction count the same, although the cloud is wide along the one and narrow along the other. *Distance in Units of Spread* divides every score by the standard deviation of its axis. Practise that next.

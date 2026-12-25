## What the matrix holds

$$
\mu = {{ mean | tex }} \qquad X = {{ X | tex }} \qquad C = \frac{1}{ {{ n }} } {{ S | tex }} = {{ C | tex }}
$$

![The rows of $X$ are the arrows from the mean $\mu$ (green) to your keypoints.](figure:centred)

Each entry of $X^\top X$ is a column of $X$ dotted with a column of $X$. So the corners of $C$ are means over your {{ n }} points:

- **top left**, ${{ C[0][0] }}$: the mean of $(x - \mu_x)^2$. That is the variance of the $x$ of your points.
- **bottom right**, ${{ C[1][1] }}$: the mean of $(y - \mu_y)^2$, the variance of the $y$.
- **the other two**, ${{ C[0][1] }}$ twice: the mean of the products $(x - \mu_x)(y - \mu_y)$. This number is the **covariance** of $x$ and $y$.

{% if lean == "down" -%}
Your covariance is positive. A product is positive for a point to the right of the mean and below it, or to the left and above it, and {% if sh.all_agree %}all your points are of this kind{% else %}these products outweigh the others{% endif %}. On the screen your cloud runs from the upper left to the lower right.
{%- else -%}
Your covariance is negative. A product is negative for a point to the right of the mean and above it, or to the left and below it, and {% if sh.all_agree %}all your points are of this kind{% else %}these products outweigh the others{% endif %}. On the screen your cloud runs from the lower left to the upper right.
{%- endif %}

These are the five numbers of the opening: two in $\mu$ and three in $C$, whose other two corners are the same number.

`np.cov` divides by $N - 1$ unless you pass `ddof=0`, so it gives other numbers for your cloud.

## Why centre first

$C$ must say how the cloud is spread, and not where it is. Shift the whole object, and $\mu$ moves with it, while $X$ and $C$ stay as they are.

Without the centring, the product is

$$
\frac{1}{ {{ n }} } P^\top P = {{ sh.raw | tex }}
$$

These numbers are large because your cloud is far from the corner of the image. They change every time the object moves.

## Next

The diagonal of $C$ holds the spread along $x$ and along $y$. But your cloud lies at a slant. How wide is it along some other direction?

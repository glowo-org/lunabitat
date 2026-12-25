## Five numbers for the whole cluster

Subtract the mean from every row of $P$. The table $X$ that is left holds each sample as seen from the mean, and $C$ is its product with itself, divided by the number of samples:

$$
\mu = {{ sh.mean }} \qquad X = {{ sh.X | tex }} \qquad C = \frac{1}{ {{ n }} } X^\top X = {% if sh.whole %}\frac{1}{ {{ n }} } {{ sh.S }} = {% endif %}{{ sh.C }}
$$

![Your samples as seen from their mean $\mu$: each segment is a row of $X$.](figure:centred)

For the tracker, $\mu$ is the colour of the object, and $C$ says how that colour changes from pixel to pixel:

- **top left**, ${{ sh.va }}$: the variance of $a$, the mean of the squares in the first column of $X$;
- **bottom right**, ${{ sh.vb }}$: the variance of $b$;
- **the other two**, ${{ sh.cov }}$ twice: the covariance, the mean of the products of the two entries of each row.

{% if sh.up -%}
Your covariance is positive. A product is positive for a sample that has more $a$ and more $b$ than the mean, or less of both, and for your samples these products outweigh the others. In the figure your cluster runs up to the right.
{%- else -%}
Your covariance is negative. A product is negative for a sample that has more $a$ than the mean and less $b$, or the other way round, and for your samples these products outweigh the others. In the figure your cluster runs down to the right.
{%- endif %}

The slip here is to skip the first step and to multiply the table $P$ as it is:

$$
\frac{1}{ {{ n }} } P^\top P = {{ sh.raw }}
$$

These numbers measure every sample from the grey at $(0, 0)$, so they mix two things: where the cluster is, and how it is spread. With them the tracker could not tell a wide cluster from one that is far from the grey. The mean already says where the cluster is, so $C$ must not say it again.

If this checkpoint was harder than it should be, the practice problem for it is *The Shape of a Cloud*.

## Next

The same cluster, and the direction along which its colour changes most.

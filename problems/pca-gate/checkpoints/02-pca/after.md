## The line along which the cluster spreads most

The variance of the scores along a unit vector $d$ is $d^\top C\,d$. It is largest along the unit eigenvector of $C$ for its largest eigenvalue, and there it is that eigenvalue. Your $C$ has

$$
\det(C - \lambda I) = \lambda^2 - {{ sh.tr }}\lambda + {{ sh.det }} = (\lambda - {{ sh.l1 }})(\lambda - {{ sh.l2 }})
$$

$$
\lambda_1 = {{ sh.l1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.l2 }}, \ q_2 = {{ sh.q2 }}
$$

The total variance is the sum of the diagonal of $C$, and the two eigenvalues add up to the same number, ${{ sh.total }}$. So

$$
\text{share of } q_1 = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{ {{ sh.l1 }} }{ {{ sh.total }} }{% if sh.share_reduced %} = {{ sh.share }}{% endif %} {% if sh.percent_exact %}={% else %}\approx{% endif %} {{ sh.percent }}\%
$$

Your pixel lies at $p - \mu = {{ sh.off }}$ from the mean. Its score is the dot product of this with $q_1$, and the rebuilt pixel is the mean plus the score times $q_1$:

$$
z = q_1 \cdot (p - \mu) = {{ sh.z }} \qquad \hat p = \mu + z\,q_1 = {{ sh.mean }} {% if sh.along < 0 %}-{% else %}+{% endif %} {{ sh.step_size }} {{ sh.t_col }} = {{ sh.back }}
$$

![The line through $\mu$ along $q_1$, your pixel $p$ (the square) and the rebuilt pixel $\hat p$ (the hollow point). The segment between them is what the score does not hold.](figure:rebuilt)

For the tracker, the one number ${{ sh.z_said }}$ stands for the pixel: it says where along the cluster the pixel lies. What it loses is the part of $p - \mu$ along $q_2$, ${{ sh.err }}$ chroma units here. Over the whole cluster, that lost part has the variance $\lambda_2 = {{ sh.l2 }}$, and the scores keep {% if not sh.percent_exact %}about {% endif %}${{ sh.percent }}\%$ of the total.

The slip here is to work with the eigenvector as it comes out of the equations, $({{ sh.t | join(', ') }})$, which has the length ${{ sh.root }}$ and not 1. The dot product and the step along the line then each come out ${{ sh.root }}$ times too long, and the rebuilt pixel lands at ${{ sh.far }}$: ${{ sh.times }}$ times too far from the mean.

If this checkpoint was harder than it should be, the practice problem for it is *Fewer Numbers per Point*.

## Next

The same cluster, and two pixels of a new frame. Which of them shows the object?

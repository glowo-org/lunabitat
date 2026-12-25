## Along the eigenvectors, no cross term

Your $M$ has $\det(M - \lambda I) = {{ sh.poly }} = {{ sh.factored }}$, so its eigenvalues are $\lambda_1 = {{ lam1 }}$ and $\lambda_2 = {{ lam2 }}$, with the unit eigenvectors

$$
q_1 = {{ sh.q1 }} \qquad q_2 = {{ sh.q2 }}
$$

Put $d = s\,q_1 + t\,q_2$ into the form. $M$ only stretches its eigenvectors, so $M d = \lambda_1 s\,q_1 + \lambda_2 t\,q_2$. Now multiply by $d^\top$ from the left. Because $q_1 \cdot q_2 = 0$, the mixed products are 0, and because both have length 1, what is left is

$$
E(d) = \lambda_1 s^2 + \lambda_2 t^2 = {{ sh.form_st }}
$$

The same surface, and no cross term. In the same way the squared length of $d$ is $s^2 + t^2$, so a unit shift has $s^2 + t^2 = 1$. Then $E$ is a mix of ${{ lam1 }}$ and ${{ lam2 }}$, with the weights $s^2$ and $t^2$ that add up to 1. It is smallest when the whole weight is on the smaller number, $s = 0$, and largest when it is on the larger, $t = 0$:

$$
E_{\min} = \lambda_2 = {{ lam2 }} \ \text{ at } d = \pm q_2 \qquad E_{\max} = \lambda_1 = {{ lam1 }} \ \text{ at } d = \pm q_1
$$

![Left: $q_1$ (blue) and $q_2$ (orange) on the circle of unit shifts. Right: the error of the unit shift at each angle, turning from the $u$ axis towards the $v$ axis. It is lowest at $\pm q_2$ and highest at $\pm q_1$, a quarter turn apart.](figure:around_the_circle)

This holds for every symmetric matrix: over unit vectors, $x^\top M x$ runs from the smallest eigenvalue to the largest.

## The axes you measured are not the extremes

{% if sh.equal_axes -%}
You measured ${{ E10 }}$ along $u$ and the same along $v$. That does not make the surface round: both values lie between ${{ lam2 }}$ and ${{ lam1 }}$.
{%- else -%}
Of the two measured unit shifts, the one along ${{ sh.axis_low }}$ has the smaller error, ${{ sh.E_axis_low }}$. But the smallest error on the circle is ${{ lam2 }}$, and it lies along $q_2$, between the axes.
{%- endif %} The diagonal of $M$ holds the errors along $u$ and $v$ only. What happens in between is in $b$.

This is why Shi–Tomasi scores a window by $\lambda_2$: it is the error in the weakest direction.

## Next

A unit shift along $q_2$ costs least. So how far can the window slide before the error reaches a given level?

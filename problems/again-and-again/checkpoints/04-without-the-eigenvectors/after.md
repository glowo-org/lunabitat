{%- set w = pw -%}
## The largest eigenvalue wins

Your three passes:

$$
x_0 = {{ w.x[0] | tex }} \ \longmapsto\ x_1 = {{ w.x[1] | tex }} \ \longmapsto\ x_2 = {{ w.x[2] | tex }} \ \longmapsto\ x_3 = {{ w.x[3] | tex }}
$$

You did not compute them, but $M$ has two eigenvectors, $q_1$ and $q_2$, and $x_0$ is some mix of them, $c_1 q_1 + c_2 q_2$. Every pass multiplies the two pieces by their eigenvalues $\lambda_1$ and $\lambda_2$. Here $\lambda_1$ is the eigenvalue that is larger in size; its sign does not count:

$$
M^k x_0 = c_1 \lambda_1^k\, q_1 + c_2 \lambda_2^k\, q_2 = \lambda_1^k \left( c_1 q_1 + c_2 \left( \frac{\lambda_2}{\lambda_1} \right)^{k} q_2 \right)
$$

For your $M$ the ratio $\lambda_2 / \lambda_1$ is about ${{ w.ratio }}$. With every pass the piece along $q_2$ falls behind by that factor{% if w.negative %}, and it changes its sign, because the ratio is negative{% endif %}. So, as long as $c_1$ is not 0, the vectors turn towards the line of $q_1$:

![Your four vectors, each scaled to the length 1. They close in on the line of $q_1$ (dashed){% if w.negative %}, from one side and then from the other{% endif %}.](figure:turning)

## What the quotient reads off

{% if w.factor > 1 -%}
Your $x_3$ points the same way as $({{ w.short | join(", ") }})$, and $M$ sends that vector to $({{ w.image | join(", ") }})$. So
{%- else -%}
$M$ sends your $x_3$ to $({{ w.image | join(", ") }})$. So
{%- endif %}

$$
r(x_3) = \frac{x_3 \cdot M x_3}{x_3 \cdot x_3} = \frac{ {{ w.top }} }{ {{ w.bottom }} } {% if w.rq_exact %}= {{ w.rq_value }}{% else %}\approx {{ w.rq }}{% endif %}
$$

Check it the old way: $\lambda^2 - {{ w.trace }}\,\lambda {{ w.det_term }} = 0$ gives $\lambda_1 = {{ w.l1 }}{% if not w.whole %} \approx {{ w.l1_decimal }}{% endif %}$. Three multiplications brought you within about ${{ w.gap }}$ of it.

This is **power iteration**: multiply, make the vector shorter again so that its numbers stay small, and repeat. The Rayleigh quotient then reads off the eigenvalue. The method needs nothing but products $Mx$, so it works for matrices that are far too large to decompose. Spectral normalisation, which keeps the training of a GAN steady, runs one step of this kind per training step.

## Divide by $x \cdot x$

The slip is to stop at $x_3 \cdot M x_3 = {{ w.undivided }}$. That number grows with the length of $x_3$. Dividing by $x_3 \cdot x_3$, the square of the length, takes the length out, and what is left depends on the direction alone.

## Next

Look at your $M$ once more: it has the same number above and below its diagonal. Such a matrix is called **symmetric**, and its eigenvectors have something special. *Two Stretches at Right Angles* is the problem to practise next.

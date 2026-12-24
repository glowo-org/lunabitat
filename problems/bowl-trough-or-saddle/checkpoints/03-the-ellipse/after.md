## A small eigenvalue makes a long axis

Along its own axes your form is ${{ sh.form_st }}$, and the curve is

$$
{{ sh.form_st }} = {{ k }}
$$

Walk along $q_2$ only, so $s = 0$: you reach the curve at $t = \sqrt{ {{ k }} / {{ lam2 }} } = {{ long }}$. Walk along $q_1$ only: you reach it at $s = \sqrt{ {{ k }} / {{ lam1 }} } = {{ short }}$. Every other point of the curve lies between these two distances, because a step of length $r$ costs at least $\lambda_2 r^2$ and at most $\lambda_1 r^2$. So the half-axes lie along the eigenvectors:

$$
\text{half-axis along } q_i = \sqrt{\frac{k}{\lambda_i}}
$$

The long one belongs to the **small** eigenvalue. Along $q_2$ the surface rises slowly, so you can go far before the error reaches $k$. The farthest point is ${{ long }}$ steps along $q_2$:

$$
d = \pm\,{{ long }}\,q_2 = \pm\,{{ sh.far }}
$$

![The ellipse $E(d) = {{ k }}$ (green) over the gradients of your window (gray arrows; equal gradients lie on each other). Its long half-axis (orange) lies along $q_2$, its short one (blue) along $q_1$; $d$ is the farthest point.](figure:uncertainty)

## The long axis on the large eigenvalue

The usual slip is to lay the long half-axis along $q_1$, because $\lambda_1$ is the larger number. Check it: ${{ long }}$ steps along $q_1$ give the error ${{ lam1 }} \cdot {{ long }}^2 = {{ lam1 * long * long }}$, far above ${{ k }}$. A large eigenvalue means a steep side, and on a steep side the error reaches $k$ after a short way.

## What the tracker sees

Look at the gray arrows. Along the long axis the brightness changes least: if your window holds an edge, the edge runs that way. And that is the direction in which the match can be off by the most: up to ${{ long }}$ pixels along the long axis, and only ${{ short }}$ across it. The two lengths differ by the factor $\sqrt{\lambda_1 / \lambda_2} = {{ sh.ratio_tex }}$, whatever $k$ is.

This rule is for the curve $d^\top M\, d = k$, where a large eigenvalue means a steep side. For another ellipse, ask first what its matrix measures.

## Next

A matching error is never negative, so it never makes a saddle. Other surfaces of vision do go below 0.

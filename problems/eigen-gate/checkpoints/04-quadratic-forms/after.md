## The surface along its own axes

Multiplied out, the form is $d^\top N\, d = a\,u^2 + 2b\,uv + c\,v^2$, with $b$ in both corners of $N$. The shift $(1, 0)$ leaves only $a = {{ E10 }}$, and $(0, 1)$ only $c = {{ E01 }}$. At $(1, 1)$ all three terms count, so $2b = {{ sh.left_sum }} = {{ sh.twice_b }}$:

$$
N = {{ sh.N | tex }}
$$

Its eigenvalues come from $\det(N - \lambda I) = {{ sh.poly_n }} = {{ sh.factored_n }}$: they are $\lambda_1 = {{ sh.n1 }}$ and $\lambda_2 = {{ sh.n2 }}$.

Measure a shift along the unit eigenvectors of $N$ instead, here called $q_1$ and $q_2$: $d = s\,q_1 + t\,q_2$. Then the mixed term is gone:

$$
E(d) = \lambda_1 s^2 + \lambda_2 t^2 = {{ sh.form_st }}
$$

**The smallest error.** A shift of length 1 has $s^2 + t^2 = 1$, so its error is a mix of ${{ sh.n1 }}$ and ${{ sh.n2 }}$. It is smallest when $s = 0$: then $E = \lambda_2 = {{ sh.n2 }}$, for a shift along $q_2$.

**The ellipse.** Walk along $q_2$ only, and the error reaches ${{ k }}$ at $t = \sqrt{ {{ k }} / {{ sh.n2 }} } = {{ sh.long }}$. Along $q_1$ only, it is there at $s = \sqrt{ {{ k }} / {{ sh.n1 }} } = {{ sh.short }}$. Those are the two half-axes{% if sh.long_decimal %}; in the form, `{{ sh.long_typed }}` is the long one, about {{ sh.long_decimal }}{% elif sh.short_decimal %}; in the form, `{{ sh.short_typed }}` is the short one, about {{ sh.short_decimal }}{% endif %}.

![The ellipse $E(d) = {{ k }}$ (green). Its long half-axis (orange) lies along $q_2$, its short half-axis (blue) along $q_1$.](figure:error_ellipse)

Say that noise alone can make the error as large as ${{ k }}$. Then the tracker cannot tell any shift inside this ellipse from no shift at all. It knows the place of the patch worst along the long axis, where the error grows slowly.

The slip here is to take $\sqrt{\lambda_1} = {{ sh.root1 }}$ and $\sqrt{\lambda_2} = {{ sh.root2 }}$ for the half-axes. Check it: a step of the length ${{ sh.root1 }}$ along $q_1$ costs $\lambda_1 \cdot \lambda_1 = {{ sh.cost }}$, not ${{ k }}$. A large eigenvalue is a steep side of the surface, so it goes with the short half-axis, $\sqrt{k / \lambda_1}$.

If this checkpoint was harder than it should be, the practice problem for it is *Bowl, Trough or Saddle*.

## Next

One more question about the structure tensor $M$ of checkpoint 3.

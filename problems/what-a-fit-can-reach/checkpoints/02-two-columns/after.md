## The division becomes an inverse

Your two patterns do not lie on one line, so $A^\top A$ has an inverse. Solve the normal equations with it, and multiply by $A$ to get the fitted patch:

$$
p = A\,w = A\,(A^\top A)^{-1} A^\top\,b
$$

Again, everything in front of $b$ is made of the patterns alone:

$$
P = A\,(A^\top A)^{-1} A^\top
$$

With a single column, $A^\top A$ is the number $a^\top a$, and this is the matrix of checkpoint 1. With your two columns:

$$
A^\top A = {{ k2.N | tex }} \qquad (A^\top A)^{-1} = \frac{1}{ {{ k2.det }} }{{ k2.adj | tex }}
$$

$$
P = \frac{1}{ {{ k2.det }} }{{ k2.raw | tex }}{% if k2.det != k2.P_den %} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}{% endif %}
$$

$$
p = P\,b = {{ k2.p | tex }} \qquad e = b - p = {{ k2.e | tex }}
$$

![Your patch $b$, its shadow $p$ (green) in the plane of the patterns, and the leftover $e$ (purple), which leaves the plane at a right angle.](figure:two_foot)

## Why not one pattern at a time?

You could project onto $a_1$, project onto $a_2$ as in checkpoint 1, and add the two shadows. For your patch this gives $({{ k2.separate | join(',\\ ') }})$, not $p = ({{ k2.p | join(',\\ ') }})$.

![Left: the shadows of $v$ on two directions that are not at a right angle add up to the red arrow, not to $v$. Right: at a right angle, they add up to $v$.](figure:separate_fails)

Your patterns are not at a right angle: $a_1 \cdot a_2 = {{ k2.a1a2 }}$. Each holds a part of the other, so the two shadows overlap. The number ${{ k2.a1a2 }}$ stands off the diagonal of $A^\top A$, and the inverse is what corrects for it.

## Next

With two columns at a right angle, there would be nothing to correct. The next checkpoint finds such columns for the same plane.

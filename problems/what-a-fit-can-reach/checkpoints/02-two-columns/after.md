## Your projection

Your patterns give

$$
A^\top A = {{ k2.N | tex }} \qquad (A^\top A)^{-1} = \frac{1}{ {{ k2.det }} }{{ k2.adj | tex }}
$$

Multiply $A$, the whole-number matrix and $A^\top$, and divide by ${{ k2.det }}$ at the end:

$$
P = \frac{1}{ {{ k2.det }} }{{ k2.raw | tex }}{% if k2.det != k2.P_den %} = \frac{1}{ {{ k2.P_den }} }{{ k2.P_num | tex }}{% endif %}
$$

Your patch splits into

$$
p = P\,b = {{ k2.p | tex }} \qquad e = b - p = {{ k2.e | tex }}
$$

![Your patch $b$, the fitted patch $p$ (green) in the plane of the patterns, and the leftover $e$ (purple) from $p$ to $b$. The leftover leaves the plane at a right angle.](figure:two_foot)

The leftover is orthogonal to both patterns:

$$
a_1 \cdot e = {{ k2.check1 }} = 0 \qquad a_2 \cdot e = {{ k2.check2 }} = 0
$$

So $p$ is the mix of the two patterns nearest to $b$, and $e$ holds nothing of either pattern.

Notice what went into $P$: your two patterns, and no patch. The next patch is projected by the same nine numbers.

## A shorter way, in three dimensions only

Your plane has a normal, and *Normals, Areas and Lines Through Points* gave it as a cross product:

$$
a_1 \times a_2 = {{ k2.cross | tex }}{% if k2.cross_factor != 1 %} = {{ k2.cross_scale }}{{ k2.n | tex }}{% endif %}
$$

Take $n = ({{ k2.n | join(',\\ ') }})$. The leftover is the part of $b$ along $n$, and a projection onto one direction is the matrix of checkpoint 1. Remove that part, and you are in the plane:

$$
P = I - \frac{n\,n^\top}{n^\top n} = I - \frac{1}{ {{ k2.nn }} }{{ k2.n_outer | tex }}
$$

This is the same matrix as above. Your leftover is $e = {{ k2.share }}$.

The shortcut works because three pixels less two patterns leave one direction. A real patch has hundreds of pixels. Remove two patterns, and hundreds of directions are left over. No cross product gives them, but the formula $A\,(A^\top A)^{-1} A^\top$ still works.

<!-- page -->

## Why not one column at a time?

You can already project onto one column. So why not project onto $a_1$, project onto $a_2$, and add the two results?

For your patch this gives $({{ k2.separate | join(',\\ ') }})$, not your $p = ({{ k2.p | join(',\\ ') }})$. The picture below shows what goes wrong, in the plane.

![Left: two directions that are not at a right angle. The shadows of $v$ on them (blue, orange), added up, give the red arrow, not $v$. Right: two directions at a right angle. Now the two shadows add up to $v$ exactly.](figure:separate_fails)

Your two patterns are not orthogonal: $a_1 \cdot a_2 = {{ k2.a1a2 }}$. Each one holds a part of the other. Project onto each of them, and the part that they share is counted twice.

Look at $A^\top A$ again. The number ${{ k2.a1a2 }}$ sits off its diagonal, twice. The factor $(A^\top A)^{-1}$ in the middle of $P$ is what corrects for it. If the two columns were orthogonal, $A^\top A$ would be diagonal, its inverse would be two divisions, and the formula would fall into two projections of the kind of checkpoint 1, added up.

So orthogonal columns make a fit simple. The next checkpoint makes the columns orthogonal.

## What the example removes

Go back to the example of the brief, the constant brightness and the ramp. Its normal is $n = (1, -2, 1)$, so

$$
I - P = \frac{1}{6}\begin{bmatrix} 1 & -2 & 1 \\ -2 & 4 & -2 \\ 1 & -2 & 1 \end{bmatrix}
$$

Remove a constant brightness and an even ramp from three pixels, and what remains is the amount of the pattern $(1, -2, 1)$: the number $b_1 - 2\,b_2 + b_3$. Vision knows this pattern well. It is the second difference. Take it along a row and along a column, add the two, and you have the Laplacian kernel that *Blur Detection by Laplacian Variance* runs over a whole image. Now you can see why that kernel is used: it does not see an overall brightness, and it does not see even shading. Both are projected out.

---
title: How many layers
kind: answer
fields: [pixel, errs]
label_pixel: "The pixel in row {{ stack.at[0] }} and column {{ stack.at[1] }} of $A_2 = \sigma_1\,u_1 v_1^\top + \sigma_2\,u_2 v_2^\top$, the picture of two layers"
label_errs: "The distances $\lVert A - A_1 \rVert_F$, $\lVert A - A_2 \rVert_F$ and $\lVert A - A_3 \rVert_F$, from top to bottom: exact, a root typed like sqrt(29)"
---
A patch with four rows and four columns has four layers. Keep all four and you have the patch. Keep only the first few and you have a picture that is close to it. How close?

**A patch stored as layers.** Your patch is kept as its singular value decomposition: four singular values, and the unit vectors $u_i$ and $v_i$ as the columns of $U$ and of $V$.

$$
\sigma_1 = {{ stack.sigma[0] }}, \quad \sigma_2 = {{ stack.sigma[1] }}, \quad \sigma_3 = {{ stack.sigma[2] }}, \quad \sigma_4 = {{ stack.sigma[3] }}
$$

$$
U = \frac12 {{ stack.U | tex }} \qquad V = \frac12 {{ stack.V | tex }}
$$

Layer $i$ is $\sigma_i\,u_i v_i^\top$, and the four layers add up to the patch:

![Your patch $A$: the sum of its four layers.](figure:stored_patch)

**Fewer layers.** $A_k$ is the sum of the first $k$ layers only:

$$
A_k = \sigma_1\,u_1 v_1^\top + \dots + \sigma_k\,u_k v_k^\top
$$

So $A_4$ is the patch itself. The distance between two patches is the Frobenius norm of their difference, as in the step before: the root of the sum of the squared differences of the pixels.

## What to submit

- The pixel in row {{ stack.at[0] }} and column {{ stack.at[1] }} of $A_2$, the picture of two layers. If it is not a whole number, type it as a decimal or as a fraction: a half is `0.5` or `1/2`.
- The three distances $\lVert A - A_1 \rVert_F$, $\lVert A - A_2 \rVert_F$ and $\lVert A - A_3 \rVert_F$, from top to bottom. Each is exact: a whole number, or a root typed like `sqrt(29)` or `3*sqrt(7)`.

<!-- hints -->
Which layers are left in $A - A_k$?

<!-- hint -->
The angle between two layers, as vectors of 16 pixels?
<!-- /hints -->

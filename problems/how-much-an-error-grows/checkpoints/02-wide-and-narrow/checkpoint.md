---
title: Wide and narrow
kind: answer
fields: [k_wide, k_narrow, move]
label_k_wide: "$\kappa$ of the wide pair, cameras 1 and 2: $A_{\text{wide}} = {{ k2.wide.A | tex }}$"
label_k_narrow: "$\kappa$ of the narrow pair, cameras 1 and 3: $A_{\text{narrow}} = {{ k2.narrow.A | tex }}$"
label_move: "How far the point of the narrow pair moves when camera 3 reads ${{ k2.eps }}$ too much and camera 1 reads exactly: the length of $\delta X$"
---
Three cameras look at one point from above. All three have the zoom 1: each row is a unit vector.

$$
a_1 = {{ k2.a[0] }} \qquad a_2 = {{ k2.a[1] }} \qquad a_3 = {{ k2.a[2] }}
$$

![Your three cameras with their lines of sight through the point: camera 1 is blue, camera 2 orange, camera 3 teal.](figure:three_units)

Two cameras are enough to find the point. Take cameras 1 and 2, the **wide pair**: their lines of sight cross at about ${{ k2.wide.angle }}°$. Or take cameras 1 and 3, the **narrow pair**: their lines of sight cross at only about ${{ k2.narrow.angle }}°$. Each pair has its matrix, one camera per row:

$$
A_{\text{wide}} = {{ k2.wide.A | tex }} \qquad A_{\text{narrow}} = {{ k2.narrow.A | tex }}
$$

No camera zooms more than another here. So whatever differs between the two condition numbers comes from the directions alone.

Then one reading goes wrong: camera 3 reads ${{ k2.eps }}$ too much, and camera 1 reads exactly. So the point that you compute from the narrow pair moves.

## What to submit

- $\kappa(A_{\text{wide}})$.
- $\kappa(A_{\text{narrow}})$.
- How far the point of the narrow pair moves: the length of $\delta X$ for the error $\delta b = (0,\ {{ k2.eps }})$.

Every answer is a whole number, a fraction or a decimal, and must be exact. The two angles above are rounded: do not compute with them.

<!-- hints -->
For the two $\kappa$: the rows have length 1. Which product uses that?

<!-- hint -->
$A$ and $A^\top$ have the same singular values.
<!-- /hints -->

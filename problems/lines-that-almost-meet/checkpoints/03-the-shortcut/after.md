## Another question, another answer

With the last entry fixed to 1, the unknowns are $x$ and $y$, and the normal equations take the top left block of $G$ and its last column:

$$
{{ a_M | tex }} \begin{bmatrix} x \\ y \end{bmatrix} = {{ a_m | tex }}, \qquad (x, y) = {{ a_fixed_tex }}
$$

The unit vector gave ${{ a_vp_tex }}$. The two pixels are about ${{ a_shift_by }}$ apart.

![Your four lines, drawn larger still: a square of 2 by 2. Green: the pixel of the unit vector, ${{ a_vp_tex }}$. Gray: the pixel of the shortcut, ${{ a_fixed_tex }}$.](figure:two_answers)

Both make $\lVert Ap \rVert$ small, but they choose among different vectors. The unit vector is the best of all $p$ with the length 1. The shortcut takes the best of all $p$ that end in 1, and those have different lengths: $(x, y, 1)$ is longer for a pixel far from $(0, 0)$, and in the same direction, a longer $p$ gives a longer $Ap$. So the shortcut leans towards the pixel $(0, 0)$.

## When the last entry should be 0

For $B$, the unit vector solves $(B^\top B - {{ b_lam_I }})\,p = 0$:

$$
B^\top B - {{ b_lam_I }} = {{ b_shift | tex }}, \qquad p = {{ b_unit_tex }}
$$

Its last entry is 0, so there is nothing to divide by: this $p$ is no pixel. In homogeneous coordinates it is a **direction**, ${{ b_d }}$. The four lines of the second camera run nearly along it. Some pairs of them cross on one side of the picture, other pairs on the other side, so the four do not run towards one pixel. *Normals, Areas and Lines Through Points* called such a vector a **point at infinity**.

![The four lines of the second camera. Green: the direction ${{ b_d }}$ that the unit vector gives, with a head at each end, because $p$ and $-p$ are the same direction. Gray: the pixel that the shortcut returns.](figure:far_point)

The shortcut cannot give this answer, because its unknown ends in 1 before any line is read. For $B$ it returns the pixel at about ${{ b_fixed }}$: a pixel in the middle of the four lines. It looks like any other answer, and nothing warns you that the lines do not meet there. A homography solved with its last entry set to 1 fails in the same way when that entry should be 0.

## What to practise next

In $Ap = 0$ every right-hand side is 0. When you solve $Ax = b$ with a measured $b$, an error in $b$ goes into $x$. How far it can move $x$ is also written in the singular values: *How Much an Error Grows*.

## The eigenvector of the smallest eigenvalue

$$
D = {{ e_D | tex }}, \qquad D^\top D = {{ e_S | tex }}, \qquad {{ e_poly }} = 0, \qquad \lambda = {{ e_big }} \ \text{or} \ {{ e_small }}
$$

The sum of the squared distances is the squared length of $Dn$, and that is the form which *Turn, Stretch, Turn* used for a stretch:

$$
\lVert Dn \rVert^2 = n^\top (D^\top D)\, n
$$

There you looked for the unit vector that a matrix stretches least. Here that vector is the answer. It is the last singular vector of $D$: the unit eigenvector of $D^\top D$ for its **smallest** eigenvalue, ${{ e_small }}$.

$$
n = {{ e_n_tex }}, \qquad c = -n \cdot \bar P = {{ e_c_tex }}, \qquad (a, b, c) = {{ e_line_tex }}
$$

The smallest sum of squares is that eigenvalue itself, ${{ e_small }}$: the square of the smallest singular value of $D$.

![Left: your line (green) with the four distances (purple), each at a right angle to it. Right: the line ${{ e_reg }}$ that *The Line Nobody Is On* would fit to the same points (gray), with its leftovers along the columns.](figure:two_leftovers)

The gray line makes other leftovers small, so it is another line. Measured at a right angle, the squared distances of your points from it add up to about ${{ e_reg_square }}$, more than your ${{ e_small }}$.

## Why the centroid

Keep $n$ fixed and move the line sideways: only $c$ changes. The four numbers $n \cdot P_i + c$ have the smallest sum of squares when their mean is 0, because the mean is the least-squares fit of one number. Then $c = -n \cdot \bar P$, and that line passes through $\bar P$.

## The slip

$D^\top D$ has a second unit eigenvector, ${{ e_t_tex }}$, for ${{ e_big }}$. It is the direction **along** your line: the points spread most along it. Typed as $(a, b)$, it gives the line through $\bar P$ that crosses yours at a right angle. Of all lines through $\bar P$, that one has the largest sum, ${{ e_big }}$. The best line takes its normal from the direction in which the points spread **least**.

This fit is called **total least squares**. *Robust Line Fitting* uses it for the points that it trusts.

## Next

Here the unknown $n$ had two entries. A point on four lines has three.

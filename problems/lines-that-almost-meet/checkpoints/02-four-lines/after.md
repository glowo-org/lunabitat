## The last singular vector, read as a pixel

The unit vector with the smallest $\lVert Ap \rVert$ is the unit eigenvector of $G$ for its smallest eigenvalue, as in checkpoint 1. So $p$ solves $(G - {{ a_lam }}I)\,p = 0$:

$$
G = {{ a_G | tex }}, \qquad G - {{ a_lam }}I = {{ a_shift | tex }}
$$

Elimination finds the null space of that matrix, as in *None, One or a Line of Them*. So does the [cross product](concept:cross-product) of two of its rows. Both give the multiples of $({{ a_w | join(', ') }})$, a vector of the length ${{ a_size }}$:

$$
p = {{ a_unit_tex }}, \qquad \text{the pixel } (x, y) = {{ a_vp_tex }}
$$

![The place where your lines almost meet, drawn larger. The hollow points are the places where two of your lines cross. The green point is your pixel ${{ a_vp_tex }}$, close to all four lines.](figure:best_point)

In checkpoint 1, $a^2 + b^2 = 1$ made every entry of $Dn$ a distance. Here the rows were taken as they came, so a line with larger numbers counts more. Write $l_1$ with ten times the numbers: it is the same line, but the pixel moves closer to it. So a careful program first scales every line to $a^2 + b^2 = 1$.

## What the four misses say

$$
Ap = {{ a_misses_tex }}
$$

The squares of your four misses add up to ${{ a_lam }}$, so $\lVert Ap \rVert = {{ a_least }}$, the smallest singular value of $A$. It says how badly the four equations disagree. If your lines met in one pixel, it would be 0, and $p$ would span the null space, as in *None, One or a Line of Them*.

## The slip

The length is fixed first, and the pixel is read last. The first two entries of the unit vector are about ${{ a_first_two }}$. That is not your pixel, which is about ${{ a_vp_decimal }}$: divide by the last entry. And the misses are those of the unit vector. For $(x, y, 1)$, the same direction with another length, each of them is about ${{ a_longer }}$ times as large.

## Where numpy does this

*Homography from Point Matches* and *Fundamental Matrix from Point Matches* take this step. There each match adds rows to $A$, and the unknown is a whole matrix written as one long vector $h$. The last thing that `np.linalg.svd(A)` returns is $V^\top$, and the last row of $V^\top$ is the unit vector with the smallest $\lVert Ah \rVert$.

## Next

A pixel ends in 1. So why find a unit vector first, and divide afterwards? The next step puts the 1 in from the start.

## From ${{ k3.raw }}$ to 1

Raw, the matrix has the columns $({{ xs | join(',\\ ') }})$ and $(1, 1, 1)$:

$$
A^\top A = \begin{bmatrix} {{ k3.square }} & {{ k3.total }} \\ {{ k3.total }} & 3 \end{bmatrix}
$$

Its two eigenvalues add up to the trace, ${{ k3.trace }}$, and their product is the determinant, ${{ k3.det }}$. So one of them is nearly the whole trace, and the other is tiny, about ${{ k3.det }} / {{ k3.trace }}$:

$$
\kappa = \sqrt{\frac{\lambda_1}{\lambda_2}} = \frac{\lambda_1}{\sqrt{\lambda_1 \lambda_2}} \approx \frac{ {{ k3.trace }} }{\sqrt{ {{ k3.det }} }} \approx {{ k3.raw }}
$$

The usual formula for $\lambda_2$ subtracts two numbers that are almost equal, so a calculator [runs out of digits](concept:float-precision) there. The determinant has no such trouble: here it is an exact whole number.

Centred, with $t = {{ k3.t }}$, the first column is $({{ k3.d | join(',\\ ') }})$. It sums to 0, and that sum is its dot product with $(1, 1, 1)$: the two columns stand at a right angle.

$$
A^\top A = \begin{bmatrix} {{ k3.dd }} & 0 \\ 0 & 3 \end{bmatrix}, \qquad \kappa = \sqrt{ {{ k3.over3 }} } \approx {{ k3.centred_plain }}
$$

Scaled as well, with $s = {{ k3.centred }}$, both columns have the length $\sqrt3$, $A^\top A$ is 3 times the identity, and $\kappa = 1$:

$$
x' = \frac{1}{s} {{ k3.d | tex }} \approx {{ k3.xn | tex }}
$$

The points did not move, and the line through them is the same line. Only the numbers that describe them changed. A condition number belongs to the way a question is written down.

## Two things make it large

Look at the two columns of $A$ as two arrows. $\kappa$ is large when one is much longer than the other, or when they are nearly parallel. Your raw columns are both: one is ${{ k3.longer }}$ times as long as the other, and the angle between them is only ${{ k3.angle }}°$.

Scaling alone repairs only the lengths: divide the raw $x_i$ by ${{ k3.t }}$ without centring, and $\kappa$ is still about ${{ k3.scaled }}$. Centring puts the arrows at a right angle. Then scaling by the ratio of their lengths brings $\kappa$ to 1.

![Purple: the line that least squares puts through your points (black, at $x = {{ k3.t }}$). Dashed: the line after $P_{{ k3.k }}$ is read one pixel lower. Red: how far apart the two lines are at $x = 0$.](figure:two_lines)

Raw, $q$ is the height of the line at $x = 0$, ${{ k3.t }}$ pixels away from your points. Read one point a single pixel lower, and there the line is ${{ k3.dq }}$ pixels off. Centred, $q$ is the height of the line in the middle of your points, and it changes by a third of a pixel.

*Homography from Point Matches* and *Fundamental Matrix from Point Matches* do the same before they build a matrix: they centre the points of each image, and divide $x$ and $y$ by one common number. This is Hartley's normalisation.

## What to practise next

You can now say how much a matrix lets an error grow, where that comes from, and when it can be repaired. That was the last skill of this block. Its gate, *One Window, Factored*, comes next.

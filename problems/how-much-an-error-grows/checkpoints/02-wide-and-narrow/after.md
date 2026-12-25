## Only the angle counts

For cameras of zoom 1, take the singular values from $A A^\top$. It holds nothing but the dot product $c$ of the two rows:

$$
A A^\top = \begin{bmatrix} 1 & c \\ c & 1 \end{bmatrix}, \qquad \sigma_1^2 = 1 + \lvert c \rvert, \qquad \sigma_2^2 = 1 - \lvert c \rvert
$$

Your wide pair has $\lvert c \rvert = {{ k2.wide.c }}$, and your narrow pair has $\lvert c \rvert = {{ k2.narrow.c }}$:

$$
\kappa(A_{\text{wide}}) = \sqrt{\frac{1 + \lvert c \rvert}{1 - \lvert c \rvert}} = \sqrt{\frac{ {{ k2.wide.plus }} }{ {{ k2.wide.minus }} }} = {{ k2.wide.kappa }}, \qquad \kappa(A_{\text{narrow}}) = \sqrt{\frac{ {{ k2.narrow.plus }} }{ {{ k2.narrow.minus }} }} = {{ k2.narrow.kappa }}
$$

For unit vectors, $\lvert c \rvert$ is the cosine of the angle $\theta$ between the two lines of sight, and the root above becomes

$$
\kappa = \frac{1}{\tan(\theta / 2)}
$$

At ${{ k2.wide.angle }}°$ that is ${{ k2.wide.kappa_plain }}$, and at ${{ k2.narrow.angle }}°$ it is ${{ k2.narrow.kappa_plain }}$. At a right angle it is 1, and no matrix has a smaller condition number. As the two lines of sight close, it grows without end.

![Suppose each reading may be off by up to ${{ k2.eps }}$, either way. Then the point lies in a band around each line of sight, and in the diamond (purple) where the two bands cross. Both pictures have the same scale. Red: where your error of ${{ k2.eps }}$ in the second camera of each pair moves the point.](figure:diamonds)

The diamond of the narrow pair is long and thin, and it is long in the direction in which both cameras look. They agree on where the point is across their lines of sight. They hardly know how far away it is.

## One wrong reading

$$
\delta X = A_{\text{narrow}}^{-1} \begin{bmatrix} 0 \\ {{ k2.eps }} \end{bmatrix} = {{ k2.dX | tex }}, \qquad \lVert \delta X \rVert = \frac{ {{ k2.eps }} }{\lvert \det A_{\text{narrow}} \rvert} = {{ k2.move }}
$$

Camera 1 still reads the same, so the point slides along the line of sight of camera 1. For unit vectors the determinant is $\sin\theta$ up to its sign: the narrower the angle, the further the slide. (Here the determinant does say something, because every zoom is fixed at 1.) The same error in camera 2 moves the point of the wide pair by only ${{ k2.move_wide }}$.

Two cameras side by side see a far point at such a narrow angle. That is why *Depth from Two Cameras* finds the depth of far things badly, and why a wider distance between the cameras helps.

## What $\kappa$ says here

An error of length ${{ k2.eps }}$ moves the point of the narrow pair by ${{ k2.eps }} / \sigma_1 \approx {{ k2.least }}$ at the least, and by ${{ k2.eps }} / \sigma_2 \approx {{ k2.most }}$ at the most. The most is $\kappa = {{ k2.narrow.kappa }}$ times the least. Your error is in one camera only, and it moves the point by something between the two: ${{ k2.move }}$.

So $\kappa$ times the error, ${{ k2.narrow.kappa }} \cdot {{ k2.eps }} = {{ k2.times }}$, is not how far the point moves. To know that, solve with the error, as you did.

## Next

The narrow pair cannot be repaired: its cameras really say little about depth. But sometimes a large condition number comes only from the way the numbers are written down. Then it can be removed.

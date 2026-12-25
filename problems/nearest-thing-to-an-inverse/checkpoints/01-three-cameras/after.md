## A matrix that leads back

The normal equations are $A^\top A\,X = A^\top b$, and your $A^\top A$ has an inverse. Move it to the other side, and the point is one matrix times the readings:

$$
A^+ = (A^\top A)^{-1} A^\top = {{ k1.Ap | tex }} \qquad A^+ b = {{ k1.X | tex }}
$$

$A^+$ was finished before any reading came in: it is made from the cameras alone. The next point costs one product, $A^+$ times its readings.

**Why it deserves the name of an inverse.** Multiply it with $A$:

$$
A^+ A = (A^\top A)^{-1}\,(A^\top A) = I
$$

So if a point $X$ gave the exact readings $b = AX$, then $A^+ b = A^+ A X = X$. From readings back to the point: that is what an inverse does.

**Why only "pseudo".** Your readings are not $AX$ for any point. $A^+$ still gives a point, and that point would give the readings $({{ k1.fitted | join(',\\ ') }})$, which miss yours by $({{ k1.left | join(',\\ ') }})$. No other point has a smaller sum of squared misses. So in the other order the product is not the identity: $A A^+ b$ are the readings of that point, not $b$ itself. $A A^+$ is the projection matrix of *What a Fit Can Reach*.

![Your three lines from close by, and $A^+ b$ (green). The dashed lines lead from it straight to each line of sight. The red ring is where the lines of cameras 1 and 2 cross.](figure:best_point)

A miss is counted in readings: it is the distance in the picture times the length of the camera's row. So a camera with a longer row pulls the point closer to its line.

## The slip

Two unknowns need only two equations. So it is tempting to drop camera 3 and to invert what is left. That gives the red ring, $({{ k1.two | join(',\\ ') }})$, and the matrix

$$
L = {{ k1.L | tex }}
$$

$L$ leads back as well: $LA = I$. Many matrices do. They differ in what they do with readings that fit no point. $L$ trusts cameras 1 and 2 and never looks at camera 3. $A^+$ is the one whose point has the smallest sum of squared misses.

In numpy, `np.linalg.pinv(A)` is $A^+$, and `np.linalg.lstsq(A, b)[0]` is $A^+ b$ without the matrix in between. A point seen by many cameras far away is found in this way.

## Next

Three cameras were more than enough. What can $A^+$ mean when the cameras are too few?

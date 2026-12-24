## The right-hand side decides

Clearing the first column takes the multipliers ${{ show.l21 }}$ and ${{ show.l31 }}$, and clearing the second takes ${{ show.l32 }}$. The system becomes

$$
\begin{aligned} {{ show.rows[0] }} &= {{ dis[0] }} \\ {{ show.rows[1] }} &= {{ show.f2 }} \\ 0 &= k - {{ show.k }} \end{aligned}
$$

The last row has lost all three unknowns: $S$ has rank 2. So no choice of $u$, $v$ and $h$ can make that row true. Only $k = {{ show.k }}$ does. With any other $k$ the three equations contradict each other, and the system has **no solution**.

Your pixels show why. They lie on one line of the image, and the third is the first plus ${{ show.t }}$ times the step from the first to the second. Along a line of the image, the disparity of a plane changes evenly, so

$$
k = {{ show.t_work }} = {{ show.k }}
$$

![The disparity along the line of your pixels, against $x$. The first two samples fix a straight line, and the third disparity must sit on it.](figure:disparity_line)

With this $k$ the last row reads $0 = 0$, and two equations are left for three unknowns. $h$ has no pivot, so it is free: choose it, and the two rows give $v$ and then $u$. For $h = {{ h0 }}$ that is

$$
q = {{ show.plane | tex }} \qquad d = {{ show.plane_formula }}
$$

A square matrix whose rank is below its size, like $S$, is called **singular**; its determinant is 0. That does not mean "no solution". It means that the right-hand side decides: no solution, or more than one.

The common slip is a right-hand side left behind. The multiplier ${{ show.l32 }}$ works on the second entry as the first step left it, ${{ show.f2 }}$. With the ${{ dis[1] }}$ you started from, you would get $k = {{ show.k_stale }}$.

## Next

One value of $h$ gave one plane. The next checkpoint describes all of them at once, and then finds out what it takes to be left with only one.

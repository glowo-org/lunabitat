## The shortest of a line of answers

Put $X = P^\top c$ into $PX = p$. Then $P P^\top c = p$, so $c = (P P^\top)^{-1} p$, and the point $P^\top c$ is one matrix times $p$:

$$
P^+ = P^\top (P P^\top)^{-1} = {{ k2.Pp | tex }} \qquad P^+ p = {{ k2.X | tex }}
$$

Your point is drawn at $p$ exactly: this time nothing is left over, because $P P^+ = (P P^\top)(P P^\top)^{-1} = I$.

But it is not the only such point. Your camera looks along $d = ({{ k2.d | join(', ') }})$: $Pd = 0$, so a step along $d$ changes nothing in the image. Every point $P^+ p + t\,d$ is drawn at $p$ too. These are all of them, one solution plus the null space, as in *None, One or a Line of Them*.

![The line of all the points that your camera draws at $p$ (blue). The gray grid is the floor $z = 0$. $P^+ p$ (green) is the point of the line nearest to the origin: the green arrow meets the line at a right angle. The red ring is where the line passes through the floor.](figure:nearest_on_the_line)

**Why $P^+ p$ is the shortest.** Your point $P^\top c$ is a mix of the two rows $r_1$ and $r_2$ of $P$: here it is ${{ k2.rows }}$. Now $Pd = 0$ says that $d$ is at a right angle to both rows, and so to every mix of them. Any other answer is $P^+ p$ plus a step at a right angle to it, and by Pythagoras it is longer:

$$
\lVert P^+ p + t\,d \rVert^2 = \lVert P^+ p \rVert^2 + t^2\,\lVert d \rVert^2
$$

## The slip

Elimination has a habit for a system like this: $z$ is free, so set $z = 0$ and solve for the other two. That gives $({{ k2.Z | join(',\\ ') }})$, the red ring. It is drawn at $p$, but its squared length is ${{ k2.len2_Z }}$ against ${{ k2.len2 }}$ for yours. And with $x$ called free, the same habit gives another point. The shortest one does not depend on such a choice.

## What it does not do

$P^+ p$ is not the point that was photographed. No matrix can find that: the camera never measured how far along its line of sight the point is. $P^+$ answers with the one point that claims nothing along $d$. That is why one view gives a line, and why depth needs a second camera.

## Next

One formula for too many equations, another for too few. The next cameras are three again.

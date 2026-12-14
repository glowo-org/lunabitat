## The disparity the third sample must have

Clearing the first column takes the multipliers ${{ show.l21 }}$ and ${{ show.l31 }}$, and clearing the second takes ${{ show.l32 }}$. The system becomes

$$
\begin{aligned} {{ show.rows[0] }} &= {{ dis[0] }} \\ {{ show.rows[1] }} &= {{ show.f2 }} \\ 0 &= k - {{ show.k }} \end{aligned}
$$

The last row has lost all three unknowns, so $S$ has two pivots: rank 2. And the equation that is left of it holds only for

$$
k = {{ show.k }}
$$

## Three pixels on one line

Why does the third disparity have no choice? Your three pixels lie on one line of the image. Starting at the first pixel, the third is ${{ show.t }}$ times the step that leads to the second. Along a line of the image the disparity of a plane changes evenly, so the third disparity is the first plus ${{ show.t }}$ times the difference:

$$
{{ show.t_work }} = {{ show.k }}
$$

The elimination knew nothing of lines, and found the same number. Three samples along one line of the image show a single cut through the surface. They agree with one another or they do not, and either way they say nothing about how the surface tilts to the sides of that cut.

## Singular, determinant 0, rank below 3

*Undoing a Warp* called a matrix **singular** when its determinant is 0, and it showed that the determinant is the product of the pivots that elimination leaves on the diagonal. Your elimination leaves a 0 in the third place of the diagonal. So $S$ is singular, and for a matrix of three rows and three columns the three statements say the same thing: singular, determinant 0, rank below 3. That problem also met your matrix: with the rows $(x_i, y_i, 1)$, the determinant is zero exactly when the three points are on one line.

It is tempting to add "and a singular system cannot be solved". Yours can, for the right $k$. Then the third equation repeats the first two, and two equations are left for three unknowns. The unknown without a pivot, $h$, is free: choose it, and the two rows give $v$ and then $u$. For $h = {{ h0 }}$ that is

$$
q = {{ show.plane | tex }} \qquad d = {{ show.plane_formula }}
$$

Put your first two pixels into it: out come ${{ dis[0] }}$ and ${{ dis[1] }}$, and the third gives ${{ show.k }}$.

## Three slips

- **A right-hand side left behind.** The multiplier ${{ show.l32 }}$ of the last step multiplies the second entry as the first step left it, ${{ show.f2 }}$, and not the ${{ dis[1] }}$ of the page. With ${{ dis[1] }}$ the answer would be $k = {{ show.k_stale }}$.
- **The free unknown crosses the equals sign.** In the rows above, the terms with $h$ stand on the left. Solving for $u$ and $v$ takes them to the right, where they change sign. Keep the signs they have on the left, and the plane that comes out gives your first pixel the disparity ${{ show.signed_at_1 }}$, not ${{ dis[0] }}$.
- **The free unknown does not move alone.** The $u$ and $v$ that go with $h = 0$ do not go with $h = {{ h0 }}$: put together, they give your first pixel the disparity ${{ show.alone_at_1 }}$. When $h$ changes, the two rows have to be solved again.

## Next

One value of $h$ gave one plane. The next checkpoint describes all of them at once, and then finds out what it takes to be left with a single one.

## The two sides go together

$$
z = {{ show.zx | tex }} \qquad \begin{bmatrix} a \\ b \\ c \end{bmatrix} = {{ show.abc | tex }}
$$

Your map sends the point $(x, y)$ to a point with $x' = {{ show.x_formula }}$. Test it on your three points: it gives the $x'$ that each match asks for.

The common slip is to forget the steps on the right-hand side, and to solve with $U$ on the left and $x'$ itself on the right. The test finds it:

![For each match: the $x'$ it asks for, the $x'$ that your row of the map gives, and the $x'$ that the row $w$ with ${Uw = x'}$ gives. That one is right for match 1 only.](figure:left_behind)

Row 1 was never changed, so the first match still comes out right. But the second point goes to ${x' = {{ show.stale_x2 }}}$, and the match asks for ${{ xs[1] }}$. The matrix and the right-hand side are two halves of the same equations: a step made on one half only leaves you with a different system.

The steps on your right-hand side were

$$
z_2 = {{ show.zx_work[0] }} = {{ show.zx[1] }} \qquad z_3 = {{ show.zx_work[1] }} = {{ show.zx[2] }}
$$

and $z_3$ uses the new $z_2$, not the second entry of $x'$.

## Next

The second row of the map, $(d, e, f)$, has the same matrix $M$ and another right-hand side. Do you have to eliminate again?

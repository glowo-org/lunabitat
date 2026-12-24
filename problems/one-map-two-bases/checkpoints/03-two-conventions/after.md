{%- set sh = pose.show -%}
## A rotation is converted on both sides

The new $x$ axis points {{ dst_axes[0] }}, the new $y$ axis {{ dst_axes[1] }} and the new $z$ axis {{ dst_axes[2] }}. So the new coordinates are read from the old ones by

$$
X' = S X \qquad S = {{ sh.S | tex }}
$$

The motion is known in the old axes. So a point with the new coordinates $X'$ goes into the old axes, moves there, and comes back:

$$
X' \ \longmapsto\ S^{-1} X' \ \longmapsto\ R\,S^{-1} X' + t \ \longmapsto\ S R S^{-1}\,X' + S t
$$

Compare with $R'X' + t'$:

$$
R' = S R S^{-1} = \frac{1}{ {{ pose.den }} } {{ sh.N2 | tex }} \qquad t' = S t = {{ sh.t2 | tex }}
$$

Points go into the rotation and come out of it, so it is converted on both sides. The translation is only added at the end, so it is converted once.

![$S$ on the left moves the rows of $R$, and $S^{-1}$ on the right moves its columns. A row keeps its colour when it moves. A red number has changed its sign.](figure:entries_move)

## One side, or both?

The common slip is to convert one side only. $SR$ gives its results in the new axes, but it still takes points in the old ones, and your program has none of those.

Sometimes one side is right. The pose of a camera, $X_{\text{cam}} = R\,X_{\text{world}} + t$, takes world coordinates and gives camera coordinates. When a loader changes only the axes of the camera, from OpenCV to OpenGL for example, the new pose is $SR$ and $St$.

So before you convert a matrix, ask in which axes the vectors go in, and in which axes they come out. Each side that changes gets its own matrix.

## Next

Last, back to the opening picture: a map of the plane, and a basis that fits it.

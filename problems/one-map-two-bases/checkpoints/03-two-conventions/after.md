{%- set sh = pose.show -%}
## In, act, back, once more

Your $S$ says how each new coordinate is read from the old ones. The new $x$ axis points {{ dst_axes[0] }}, the new $y$ axis {{ dst_axes[1] }} and the new $z$ axis {{ dst_axes[2] }}:

$$
X' = S X \qquad S = {{ sh.S | tex }}
$$

Now take a point with the new coordinates $X'$ and follow the three steps:

$$
X' \ \longmapsto\ S^{-1} X' \ \longmapsto\ R\,S^{-1} X' + t \ \longmapsto\ S\,(R\,S^{-1} X' + t) = S R S^{-1}\,X' + S t
$$

Compare with $R'X' + t'$:

$$
R' = S R S^{-1} \qquad t' = S t
$$

The rotation is converted on both sides, because points go into it and come out of it. The translation $t$ is added at the end, in the old axes, so it is converted once.

Your $S$ only moves coordinates to other places and changes signs. To undo it, move them back: its inverse is its transpose, $S^{-1} = S^\top$. A later problem of this block shows which matrices have this property. For your numbers:

$$
R' = \frac{1}{ {{ pose.den }} } {{ sh.N2 | tex }} \qquad t' = {{ sh.t2 | tex }}
$$

![Every entry of $R$ is in $R'$, at another place. A row keeps its colour when it moves. A red number has changed its sign.](figure:entries_move)

## The formula of checkpoint 2, from the other side

The new axes, written in the old coordinates, are a basis. Put them into the columns of a matrix $P$, as always. Then $P$ turns new coordinates into old ones, so $P = S^{-1}$, and

$$
R' = P^{-1} R\,P
$$

In checkpoint 2 you had $A = P D P^{-1}$. It is the same statement, solved for the other matrix: there you knew the map in the basis of $P$ and wanted it in the usual basis, and here it is the other way round. In both, the matrix on the right converts the coordinates that come in into the basis of the matrix in the middle, and the matrix on the left converts the result out again.

## What stays the same

$R$ and $R'$ are one rotation, so everything that belongs to the rotation itself is the same in both.

Add the diagonal of each: both sums are ${{ sh.trace }}$. This sum is called the **trace**, and for a rotation it fixes the angle of the turn. A change of basis never changes it.

And the axis of the turn is one line in space. In the old axes it runs along $({{ turn_axis | join(", ") }})$, and $R$ leaves that vector as it is. In the new axes the same line runs along $S$ times that vector, $({{ turn_axis_new | join(", ") }})$, and $R'$ leaves it as it is.

![The axis of the turn (purple) is the same arrow in both pictures. Only its three coordinates differ.](figure:same_axis)

## One side, or both?

A common mistake is to convert only one side:

$$
S R = {{ sh.left_only | tex }}
$$

This matrix takes a point in the old axes and gives the result in the new ones. It is wrong here, because your program gives its points in the new axes.

But sometimes one side is right. The pose of a camera in a world is written $X_{\text{cam}} = R\,X_{\text{world}} + t$: world coordinates go in, and camera coordinates come out. If only the camera gets new axes and the world keeps its own, then $R' = SR$ and $t' = St$, with nothing on the right. A loader that reads camera poses made for OpenCV into a renderer built on OpenGL does this.

So before you convert a matrix, ask two questions. In which axes are the vectors that go in? In which axes are the vectors that come out? Each side that changes gets its own matrix.

## Next

In all three checkpoints the two bases were given. The last one turns to the question of the opening picture: what a map looks like in a basis that fits it.

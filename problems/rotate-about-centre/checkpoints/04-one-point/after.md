## From the right

{% if chain.stated4 == "code" -%}
In `M @ X`, which is `{{ chain.last4 }} @ {{ chain.first4 }} @ X`, the factor next to the point is ${{ chain.first4 }}$. So ${{ chain.first4 }}$ acts first, although it is written last.
{%- else -%}
In $MX = {{ chain.last4 }}{{ chain.first4 }}X$, the factor next to the point is ${{ chain.first4 }}$. So ${{ chain.first4 }}$ acts first, although it is written last.
{%- endif %} A rigid motion turns, then shifts:

$$
R_{{ chain.first4 }}\,X + t_{{ chain.first4 }} = {{ chain.show.turned_X | tex }} + {{ chain.show.t_first4 | tex }} = {{ chain.show.mid4 | tex }}
$$

That is the place in between. ${{ chain.last4 }}$ takes it from there:

$$
R_{{ chain.last4 }} {{ chain.show.mid4 | tex }} + t_{{ chain.last4 }} = {{ chain.show.turned_mid | tex }} + {{ chain.show.t_last4 | tex }} = {{ chain.show.end4 | tex }}
$$

You did not need the product ${{ chain.last4 }}{{ chain.first4 }}$ for this. The rule $({{ chain.last4 }}{{ chain.first4 }})X = {{ chain.last4 }}({{ chain.first4 }}X)$ lets you work a chain from the right, one matrix times one vector at a time, and that is the cheap way for a single point. For a million points, it is cheaper to multiply the matrices once and apply the one product to every point. You may put the brackets wherever the work is least. You may not change the order of the factors.

## The same point through the other chain

Checkpoint 3 chained the same two motions the other way round, with ${{ chain.first3 }}$ acting first: its matrix was ${{ chain.last3 }}{{ chain.first3 }}$. You found its blocks there, and they send your point to

$$
{{ chain.show.R3 | tex }} {{ chain.X | tex }} + {{ chain.show.t3 | tex }} = {{ chain.show.end3 | tex }}
$$

and not to $({{ chain.show.end4 | join(", ") }})$.

![$X$ (hollow) through your chain (solid arrows) and through the chain of checkpoint 3 (dashed): both the stop in between and the end differ.](figure:chains)

The two motions are the same, and the point is the same. Only the order differs, and neither the place in between nor the place at the end survives the swap.

<!-- page -->

## Where vision chains its maps

**Camera poses.** OpenCV keeps a camera's pose from world to camera: a rigid motion that takes a point from the coordinates of the world to the coordinates of the camera, $X_1 = R_1 X_w + t_1$. A second camera is often known only relative to the first, $X_2 = R_{21} X_1 + t_{21}$. To get the world as the second camera sees it, multiply with the first step on the right:

$$
\begin{bmatrix} R_{21} & t_{21} \\ 0 & 1 \end{bmatrix} \begin{bmatrix} R_1 & t_1 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} R_{21} R_1 & R_{21}\,t_1 + t_{21} \\ 0 & 1 \end{bmatrix}
$$

That is checkpoint 3. Visual odometry and SLAM do this for every new frame: they multiply the motion since the last frame onto the left of the chain so far. Multiply it onto the right, or add the translations, and the path of the camera is wrong from the next frame on. Code that keeps poses the other way, from camera to world, multiplies each new motion onto the right, for the same reason: there, the new motion is the one that acts first on a point of the new frame. *Pinhole Camera Projection* writes one more factor on the left, $K\,(RX + t)$: the camera matrix $K$ acts last, after the pose.

**Turning an image.** `cv2.getRotationMatrix2D` is $T(c)\,R\,T(-c)$ with the product already worked out, as checkpoint 2 showed.

**Augmentation pipelines.** You write a pipeline as a list, `[stretch, rotate, shift]`, and it runs from left to right. The one matrix that does it all is `shift @ rotate @ stretch`, which reads from right to left. Libraries fold a whole pipeline into a single matrix like this, because one warp with one interpolation gives a sharper picture than three warps in a row. Whoever writes that fold has to turn the list round.

**Points as rows.** *Points as Rows* kept a table of points with one point per row, and there the chain reads the other way: `points @ F.T @ L.T` for "first $F$, then $L$". It is the same rule seen from the other side. The points now stand on the left, so the matrix next to them is on the left as well.

## One line to keep

$$
(AB)\,x = A\,(Bx)
$$

In a product, the factor next to the vector acts first. Before you multiply two maps, say aloud which of them the point meets first, and put that one next to the point.

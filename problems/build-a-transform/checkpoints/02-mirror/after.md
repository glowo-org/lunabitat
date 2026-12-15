## Where the two arrows land

Count angles from the $x$ axis towards the $y$ axis, as in checkpoint 1. {% if mirror.frame == "paper" -%}
On paper, with $y$ up, a line that rises to the right points towards positive $y$, and one that falls to the right points towards negative $y$.
{%- else -%}
On a screen, with $y$ down, a line that rises to the right points towards **negative** $y$, because $y$ gets smaller as you go up the screen. A line that falls to the right points towards positive $y$.
{%- endif %} So your mirror line is at the angle $\varphi = {{ mirror.show.s }}^\circ$.

The line is always halfway between an arrow and its image. So an arrow at the angle $\alpha$ comes back at the angle $2\varphi - \alpha$.

- $e_1$, at $0^\circ$, lands at $2\varphi = {{ mirror.show.double }}^\circ$, on the point $({{ mirror.show.e1 | join(", ") }})$.
- $e_2$, at $90^\circ$, lands at $2\varphi - 90^\circ = {{ mirror.show.e2_raw }}^\circ${% if mirror.show.e2_raw != mirror.show.e2_at %}, the same direction as ${{ mirror.show.e2_at }}^\circ${% endif %}, on the point $({{ mirror.show.e2 | join(", ") }})$.

$$
M = {{ mirror.show.M | tex }}
$$

![$Me_1$ and $Me_2$, where $e_1$ and $e_2$ (faint) land. $e_1$ is ${{ mirror.deg }}^\circ$ from the line on one side, and $Me_1$ is ${{ mirror.deg }}^\circ$ from it on the other side.](figure:mirrored)

For a mirror line at any angle $\varphi$, the same two steps give

$$
\begin{bmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{bmatrix}
$$

The angle is doubled because $e_1$ has to reach the line and then go as far again.

## A mirror is not a turn

![The turn $T$ by $2\varphi$ and your mirror $M$ on the letter F (dashed: before). $e_1$ lands on the same place; $e_2$ lands on opposite points, and only the mirror makes the F read backwards.](figure:mirror_vs_turn)

Look at the two blue arrows: the turn by $2\varphi = {{ mirror.show.double }}^\circ$, call it $T$, sends $e_1$ to the same place as your mirror. So the first column of $M$ is also the first column of $T$. The two maps differ on $e_2$, the orange arrow.

$$
T = {{ mirror.show.turn | tex }} \qquad M = {{ mirror.show.M | tex }}
$$

The turn keeps $e_2$ a quarter turn ahead of $e_1$, at ${{ mirror.show.turn_e2_at }}^\circ$. The mirror puts it a quarter turn behind, at ${{ mirror.show.e2_at }}^\circ$, the opposite point of the circle. So the step from $e_1$ to $e_2$ goes one way round before the mirror and the other way round after it. The sheet has been turned over, and writing on it reads backwards. No turn does that, so no rotation matrix is a mirror, whatever its angle.

## The point

$Q = {{ mirror.show.on_basis }}$, and its mirror image is

$$
M\,Q = {{ mirror.show.on_columns }} = {{ mirror.show.image | tex }}
$$

![$Q$ (hollow) and $MQ$: straight across the mirror line, at the same distance from it.](figure:point_mirrored)

## Flips in a training pipeline

The two flips of data augmentation are mirrors in the axes, and you can write their matrices without a sketch. A left-right flip has the $y$ axis as its mirror line: $e_1$ lands on $-e_1$ and $e_2$ stays. An up-down flip has the $x$ axis as its mirror line.

$$
\text{left-right:}\ \ \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix} \qquad \text{up-down:}\ \ \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
$$

Reversing the direction of $y$ moves neither axis, so these two matrices are the same with $y$ up and with $y$ down. As with the turn, the origin is at the centre of the image.

Try it below. The widget starts with your $M$. Drag the blue tip to $(-1, 0)$ and the orange tip to $(0, 1)$: that is the left-right flip, and the F reads backwards. Then put the orange tip a quarter turn ahead of the blue one, as a turn would: the F reads normally again.

![Your $M$ as a map of the {{ mirror.medium }}, with $y$ {{ mirror.y }}. The blue arrow is where $e_1$ lands, the orange one where $e_2$ lands; the matrix under it has them as its columns.](figure:flip_widget)

A flipped image needs more care than a turned one. Its points go through $M$ as before, but a mirror exchanges left and right, so labels that name a side have to be exchanged too. After a left-right flip, the keypoint labelled "left eye" sits on what now looks like a right eye. Forgetting this is a classic bug in pose estimation.

## Next

So far the map was described in words, and you built its matrix. Now a program gives you the matrix, and you find the words.

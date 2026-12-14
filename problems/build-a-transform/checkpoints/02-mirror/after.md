## Where the two arrows land

Count angles from the $x$ axis towards the $y$ axis, as in checkpoint 1. {% if mirror.frame == "paper" -%}
On paper, with $y$ up, a line that rises to the right points towards positive $y$, and one that falls to the right towards negative $y$.
{%- else -%}
On a screen, with $y$ down, a line that rises to the right points towards **negative** $y$, since $y$ gets smaller up the screen. A line that falls to the right points towards positive $y$.
{%- endif %} So your mirror line is at the angle $\varphi = {{ mirror.show.s }}^\circ$.

The line stays halfway between an arrow and its image. An arrow at the angle $\alpha$ therefore comes back at the angle $2\varphi - \alpha$.

- $e_1$, at $0^\circ$, lands at $2\varphi = {{ mirror.show.double }}^\circ$, on the point $({{ mirror.show.e1 | join(", ") }})$.
- $e_2$, at $90^\circ$, lands at $2\varphi - 90^\circ = {{ mirror.show.e2_raw }}^\circ${% if mirror.show.e2_raw != mirror.show.e2_at %}, the same direction as ${{ mirror.show.e2_at }}^\circ${% endif %}, on the point $({{ mirror.show.e2 | join(", ") }})$.

$$
M = {{ mirror.show.M | tex }}
$$

For a mirror line at any angle $\varphi$, the same two steps give

$$
\begin{bmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{bmatrix}
$$

The angle is doubled because $e_1$ has to reach the line and then go as far again.

## A mirror is not a turn

The first column of $M$ is also the first column of the turn by $2\varphi = {{ mirror.show.double }}^\circ$: both maps send $e_1$ to the same place. They part on $e_2$.

$$
\text{the turn:}\ \ {{ mirror.show.turn | tex }} \qquad \text{your mirror:}\ \ {{ mirror.show.M | tex }}
$$

The turn keeps $e_2$ a quarter turn ahead of $e_1$, at ${{ mirror.show.turn_e2_at }}^\circ$. The mirror puts it a quarter turn behind, at ${{ mirror.show.e2_at }}^\circ$, the opposite point of the circle. The step from $e_1$ to $e_2$ was a quarter turn in one sense before the mirror and is a quarter turn in the other sense after it. The sheet has been turned over, and writing on it now reads backwards. No turn does that, so no rotation matrix is a mirror, whatever its angle.

## The point

$Q = {{ mirror.show.on_basis }}$, and its mirror image is

$$
M\,Q = {{ mirror.show.on_columns }} = {{ mirror.show.image | tex }}
$$

## Flips in a training pipeline

The two flips of data augmentation are mirrors in the axes, and their matrices need no sketch. A left-right flip has the $y$ axis as its mirror line: $e_1$ lands on $-e_1$ and $e_2$ stays. An up-down flip has the $x$ axis.

$$
\text{left-right:}\ \ \begin{bmatrix} -1 & 0 \\ 0 & 1 \end{bmatrix} \qquad \text{up-down:}\ \ \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}
$$

Reversing the direction of $y$ moves neither axis, so these two matrices are the same with $y$ up and with $y$ down. As with the turn, the origin is at the centre of the image.

A flipped image needs more care than a turned one. Its points go through $M$ as before, but a mirror exchanges left and right, so labels that name a side have to be exchanged too: after a left-right flip, the keypoint labelled "left eye" sits on what now looks like a right eye. Forgetting this is a classic bug in pose estimation.

## Next

So far the map was described in words and you built its matrix. Now a program hands you the matrix, and the words are yours to find.

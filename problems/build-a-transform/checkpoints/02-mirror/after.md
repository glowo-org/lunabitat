## Twice the angle of the line

Count angles from the $x$ axis towards the $y$ axis, as in checkpoint 1. {% if mirror.frame == "paper" -%}
With $y$ up, a line that {{ mirror.slope }} to the right points towards {% if mirror.slope == "rises" %}positive{% else %}negative{% endif %} $y$,
{%- else -%}
With $y$ down, a line that {{ mirror.slope }} to the right points towards {% if mirror.slope == "rises" %}**negative**{% else %}positive{% endif %} $y$,
{%- endif %} so your mirror line is at the angle $\varphi = {{ mirror.show.s }}^\circ$.

The line is halfway between an arrow and its image. So an arrow at the angle $\alpha$ lands at $2\varphi - \alpha$:

- $e_1$, at $0^\circ$, lands at $2\varphi = {{ mirror.show.double }}^\circ$, on the point $({{ mirror.show.e1 | join(", ") }})$.
- $e_2$, at $90^\circ$, lands at $2\varphi - 90^\circ = {{ mirror.show.e2_raw }}^\circ${% if mirror.show.e2_raw != mirror.show.e2_at %}, the same direction as ${{ mirror.show.e2_at }}^\circ${% endif %}, on the point $({{ mirror.show.e2 | join(", ") }})$.

![$Me_1$ and $Me_2$, where $e_1$ and $e_2$ (faint) land. $e_1$ and $Me_1$ are both ${{ mirror.deg }}^\circ$ from the line, on opposite sides.](figure:mirrored)

With $Q = {{ mirror.show.on_basis }}$, this gives

$$
M = {{ mirror.show.M | tex }} \qquad M\,Q = {{ mirror.show.image | tex }}
$$

and for a mirror line at any angle $\varphi$

$$
\begin{bmatrix} \cos 2\varphi & \sin 2\varphi \\ \sin 2\varphi & -\cos 2\varphi \end{bmatrix}
$$

## A mirror is not a turn

The slip is to stop after $e_1$ and write the matrix of the turn by $2\varphi$, call it $T$. Its first column is the same as yours, but its second is the opposite:

$$
T = {{ mirror.show.turn | tex }}
$$

![The turn $T$ and your mirror $M$ on the letter F (dashed: before). $e_1$ lands on the same place, $e_2$ on opposite points.](figure:mirror_vs_turn)

The turn keeps $e_2$ a quarter turn ahead of $e_1$; the mirror puts it a quarter turn behind. The sheet has been turned over, so writing on it reads backwards. No turn does that.

The left-right flip of a training pipeline is the mirror in the $y$ axis: $e_1$ lands on $-e_1$ and $e_2$ stays. Labels that name a side must then be exchanged too: the keypoint "left eye" now sits on what looks like a right eye.

## Next

So far the map was described in words, and you built its matrix. Now a program gives you the matrix, and you find the words.

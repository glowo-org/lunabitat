## Two landing points

{% if turn.frame == "paper" -%}
On paper, with $y$ up, angles counted from the $x$ axis towards the $y$ axis grow counter-clockwise.
{%- else -%}
On a screen, with $y$ down, angles counted from the $x$ axis towards the $y$ axis grow **clockwise** as you look at it.
{%- endif %} Your turn is {{ turn.sense }}, so it {% if turn.show.t > 0 %}adds ${{ turn.deg }}^\circ$ to the angle of every arrow{% else %}takes ${{ turn.deg }}^\circ$ off the angle of every arrow{% endif %}.

- $e_1$ starts at $0^\circ$ and lands at ${{ turn.show.t }}^\circ$, on the point $({{ turn.show.e1 | join(", ") }})$.
- $e_2$ starts at $90^\circ$ and lands at ${{ turn.show.t_e2 }}^\circ$, on the point $({{ turn.show.e2 | join(", ") }})$.

Side by side, they are the matrix, and $K = {{ turn.show.on_basis }}$ lands on the same combination of them:

$$
R = {{ turn.show.R | tex }} \qquad R\,K = {{ turn.show.image | tex }}
$$

For a turn that adds any angle $\theta$, the same two questions give the matrix of the formula tables:

$$
\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

## Which way $y$ points decides the sign

![Left: your turn. $Re_1$ and $Re_2$ are where $e_1$ and $e_2$ (faint) land. Right: the same four numbers, drawn with $y$ pointing the other way.](figure:turned)

A matrix does not know how it will be drawn. On {{ words.turn_other_medium }}, your $R$ turns the picture {{ words.turn_other_sense }}. To turn it {{ turn.sense }} there, the minus sign has to move to the other sine:

$$
{{ turn.show.back | tex }}
$$

On your {{ turn.medium }}, this matrix is the common slip. It sends $e_1$ to $({{ turn.show.back_e1 | join(", ") }})$, ${{ turn.deg }}^\circ$ round the circle the other way. It is a rotation matrix too, so none of its numbers looks wrong.

Libraries differ in the same way: for a positive angle, OpenCV's `cv2.getRotationMatrix2D` turns the image counter-clockwise on the screen, and its minus sign is in the bottom row. When you are not sure, send $e_1$ through the matrix and see where it lands.

## Next

A turn moves the sheet without lifting it. The next map picks the sheet up and puts it back face down.

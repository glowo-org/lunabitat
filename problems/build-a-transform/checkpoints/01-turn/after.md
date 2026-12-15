## Two landing points

{% if turn.frame == "paper" -%}
On paper, with $y$ up, an arrow that swings from the positive $x$ axis towards the positive $y$ axis moves counter-clockwise.
{%- else -%}
On a screen, with $y$ down, the positive $y$ axis points to the bottom of the screen. So an arrow that swings from the positive $x$ axis towards the positive $y$ axis moves **clockwise** as you look at it.
{%- endif %} Your turn is {{ turn.sense }}, so it {% if turn.show.t > 0 %}moves every arrow that way and adds ${{ turn.deg }}^\circ$ to its angle{% else %}moves every arrow the other way and takes ${{ turn.deg }}^\circ$ off its angle{% endif %}.

- $e_1$ starts at $0^\circ$ and lands at ${{ turn.show.t }}^\circ$, on the point $({{ turn.show.e1 | join(", ") }})$.
- $e_2$ starts at $90^\circ$ and lands at ${{ turn.show.t_e2 }}^\circ$, on the point $({{ turn.show.e2 | join(", ") }})$.

Put the two landing points side by side, and you have the matrix:

$$
R = {{ turn.show.R | tex }}
$$

![Left: your turn. $Re_1$ and $Re_2$ are where $e_1$ and $e_2$ (faint) land, still a quarter turn apart. Right: the same matrix drawn with $y$ pointing the other way.](figure:turned)

## One matrix, two pictures

Call $\theta$ the angle that a turn adds to every arrow, counted from the $x$ axis towards the $y$ axis as above. Yours is $\theta = {{ turn.show.t }}^\circ$. Then $e_1$ lands at the angle $\theta$, $e_2$ at $90^\circ + \theta$, and the matrix of the turn is

$$
\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

This is the rotation matrix of the formula tables. You do not need to memorise where its minus sign goes. For a small positive $\theta$, $e_2$ leaves the $y$ axis towards the side where $x$ is negative, so its landing point has a negative $x$.

Now look at the two halves of the figure. They show the same four numbers. On your {{ turn.medium }} the turn looks {{ turn.sense }}; on {{ words.turn_other_medium }} the same matrix turns the picture {{ words.turn_other_sense }}. A matrix does not know how it will be drawn. So you cannot trust a library's "angle" until you know its convention. OpenCV's `cv2.getRotationMatrix2D`, for example, calls an angle positive when the image turns counter-clockwise on the screen, and for a positive angle its matrix has the minus sign in the bottom row. To settle the question, send $e_1$ through the matrix and look where it lands.

## The slip to watch for

If you put the minus sign on the other sine, you get

$$
{{ turn.show.back | tex }}
$$

Its first column says where it sends $e_1$: to $({{ turn.show.back_e1 | join(", ") }})$, which is ${{ turn.deg }}^\circ$ round the circle the other way. This is also a rotation matrix: the turn back, which undoes yours. None of its four numbers looks wrong, and that is why the slip is so common.

## The point follows the basis

$K = {{ turn.show.on_basis }}$, so after the turn it is at

$$
R\,K = {{ turn.show.on_columns }} = {{ turn.show.image | tex }}
$$

![$K$ (hollow) and $RK$: the same distance from the origin, turned by ${{ turn.deg }}^\circ$ like $e_1$ and $e_2$.](figure:point_rides)

{% if turn.frame == "image" -%}
An augmentation pipeline has to do this to its labels. When it turns a training image, every keypoint and every corner of a box goes through the same matrix. If not, the labels no longer sit on the things they name. Here the origin was at the centre of the image. With the origin in the top-left corner, where pixel indices have it, a turn about the centre also needs a shift. A later problem of this block covers it.
{%- else -%}
A training pipeline that turns its images by a random angle (data augmentation) has to do this to its labels: every keypoint and every corner of a box goes through the same matrix as the picture, or the labels no longer sit on the things they name. The pipeline works in image coordinates, where $y$ points down. There, a turn that looks {{ turn.sense }} has the matrix of the slip above: the minus sign moves to the other sine.
{%- endif %}

## Next

A turn moves the sheet without lifting it. The next map picks the sheet up and puts it back face down.

## Two landing points

{% if turn.frame == "paper" -%}
On paper, with $y$ up, an arrow that swings from the positive $x$ axis towards the positive $y$ axis moves counter-clockwise.
{%- else -%}
On a screen, with $y$ down, the positive $y$ axis points to the bottom of the screen. An arrow that swings from the positive $x$ axis towards the positive $y$ axis therefore moves **clockwise** as you look at it.
{%- endif %} Your turn is {{ turn.sense }}, so it {% if turn.show.t > 0 %}carries every arrow that way and adds ${{ turn.deg }}^\circ$ to its angle{% else %}carries every arrow the other way and takes ${{ turn.deg }}^\circ$ off its angle{% endif %}.

- $e_1$ starts at $0^\circ$ and lands at ${{ turn.show.t }}^\circ$, on the point $({{ turn.show.e1 | join(", ") }})$.
- $e_2$ starts at $90^\circ$ and lands at ${{ turn.show.t_e2 }}^\circ$, on the point $({{ turn.show.e2 | join(", ") }})$.

Side by side, the two landing points are the matrix:

$$
R = {{ turn.show.R | tex }}
$$

## One matrix, two pictures

Call $\theta$ the angle that a turn adds to every arrow, counted from the $x$ axis towards the $y$ axis as above. Yours is $\theta = {{ turn.show.t }}^\circ$. Then $e_1$ lands at the angle $\theta$ and $e_2$ at $90^\circ + \theta$, and the matrix of the turn is

$$
\begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

This is the rotation matrix of the formula tables. Its minus sign is nothing to memorise: for a small positive $\theta$, $e_2$ leaves the $y$ axis towards the side where $x$ is negative, so its landing point has a negative $x$.

The matrix holds four numbers, and numbers do not know how they will be drawn. On paper, with $y$ up, a positive $\theta$ is a counter-clockwise turn. On a screen, with $y$ down, the same matrix turns the picture **clockwise**. So a library's "angle" cannot be trusted before you know its convention. OpenCV's `cv2.getRotationMatrix2D`, for one, calls an angle positive when the image turns counter-clockwise on the screen, and the matrix it returns for a positive angle has its minus sign in the bottom row. Sending $e_1$ through a matrix and looking where it lands settles the question every time.

## The slip to watch for

Put the minus sign on the other sine and you get

$$
{{ turn.show.back | tex }}
$$

Its first column is where it sends $e_1$: to $({{ turn.show.back_e1 | join(", ") }})$, which is ${{ turn.deg }}^\circ$ round the circle in the opposite sense. It is a rotation matrix too, that of the turn back, and it undoes yours. None of its four numbers looks wrong, which is why the slip is so common.

## The point follows the basis

$K = {{ turn.show.on_basis }}$, so after the turn it is at

$$
R\,K = {{ turn.show.on_columns }} = {{ turn.show.image | tex }}
$$

{% if turn.frame == "image" -%}
An augmentation pipeline has to do this to its labels. When it turns a training image, every keypoint and every corner of a box goes through the same matrix, or the labels no longer sit on the things they name. Here the origin was at the centre of the image. With the origin in the top-left corner, where pixel indices have it, a turn about the centre takes a shift as well, and a later problem of this block gets to it.
{%- else -%}
A training pipeline that turns its images by a random angle (data augmentation) has to do this to its labels: every keypoint and every corner of a box goes through the same matrix as the picture, or the labels no longer sit on the things they name. The pipeline works in the coordinates of an image, where $y$ points down, and there a turn that looks {{ turn.sense }} has the other of the two matrices.
{%- endif %}

## Next

A turn moves the sheet without lifting it. The next map picks the sheet up and lays it back face down.

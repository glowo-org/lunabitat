## The first column is an arrow

The first column of $A$ is where $A$ sends $e_1$: the arrow $({{ read.show.A.e1 | join(", ") }})$. Before, $e_1$ had length 1 and lay on the $x$ axis. So the length of the arrow is the scale, and its direction is the angle:

$$
\text{scale of } A = \sqrt{ {{ read.show.A.squares }} } = {{ read.show.A.scale }} \qquad \text{scale of } B = \sqrt{ {{ read.show.B.squares }} } = {{ read.show.B.scale }}
$$

![Your two answers: the angle from the $x$ axis to each first column, with the sign this page gives it.](figure:read_both)

The second column adds nothing new. Write $s$ for the length of the arrow $(a, b)$ and $\theta$ for its angle, counted from the $x$ axis towards the $y$ axis. Then $a = s\cos\theta$ and $b = s\sin\theta$, and the matrix is the turn of checkpoint 1 with every entry multiplied by $s$:

$$
\begin{bmatrix} a & -b \\ b & a \end{bmatrix} = s \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix}
$$

With $\theta = 0$ only the scale is left:

$$
\begin{bmatrix} s & 0 \\ 0 & s \end{bmatrix}
$$

Two different numbers on the diagonal stretch $x$ and $y$ by different factors.

## The angle needs both signs

$\tan\theta = b / a$, so it is tempting to stop at $\arctan(b / a)$. For ${{ read.show.front }}$, whose $a$ is positive, that works. For ${{ read.show.back }}$ it gives ${{ read.show[read.show.back].atan }}^\circ$, but the arrow is at ${{ read.show[read.show.back].towards_y }}^\circ$.

![${{ read.show.back }}e_1$ (blue) and the arrow that $\arctan(b/a)$ describes (red, dashed). Both angles are counted from the $x$ axis towards the $y$ axis.](figure:atan_trap)

The quotient $b / a$ cannot tell $(a, b)$ from $(-a, -b)$, the arrow in the opposite direction. The function `atan2(b, a)` looks at both signs and gives the right angle. A tracker's code reads the angle of its matrix `M` with `np.arctan2(M[1, 0], M[0, 0])`.

To the eye, a turn from the $x$ axis towards the $y$ axis is {{ read.show.towards_y }} {% if read.frame == "paper" %}on paper, with $y$ up{% else %}on a screen, with $y$ down{% endif %}. {% if read.show.sign > 0 -%}
This page called that sense positive, so the angles stay as they are:
{%- else -%}
This page called the other sense positive, so both angles change sign:
{%- endif %} ${{ read.show.A.angle }}^\circ$ for $A$ and ${{ read.show.B.angle }}^\circ$ for $B$.

## Next

A turn, a mirror and a scaling like this one keep every square a square. The last map of this problem does not.

## Where $e_1$ goes

The first column of $A$ is where it sends $e_1$: the point $({{ read.show.A.e1 | join(", ") }})$. That arrow had the length 1, and now has the length

$$
\sqrt{ {{ read.show.A.squares }} } = {{ read.show.A.scale }}
$$

which is the scale of $A$. The second column, $({{ read.show.A.e2 | join(", ") }})$, is as long as the first and a quarter turn ahead of it, from $x$ towards $y$. That is where a turn leaves $e_2$ relative to $e_1$, so the unit square comes out as a square again, larger and turned. The shape of the matrix guarantees it: with $s$ for the scale and $\theta$ for the angle of the arrow $(a, b)$, counted from the $x$ axis towards the $y$ axis,

$$
\begin{bmatrix} a & -b \\ b & a \end{bmatrix} = s \begin{bmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{bmatrix} \qquad a = s\cos\theta \quad b = s\sin\theta
$$

which is the turn of checkpoint 1 with every entry multiplied by $s$. For $B$ the same reading gives the scale $\sqrt{ {{ read.show.B.squares }} } = {{ read.show.B.scale }}$.

## The angle and its quadrant

$\tan\theta = b / a$, and it is tempting to stop at $\theta = \arctan(b / a)$. For ${{ read.show.front }}$, whose $a$ is positive, that works. For ${{ read.show.back }}$ it gives

$$
\arctan\!\left(\tfrac{ {{ read.show[read.show.back].b }} }{ {{ read.show[read.show.back].a }} }\right) = {{ read.show[read.show.back].atan }}^\circ
$$

That is the angle of an arrow in the half plane where $x$ is positive, and ${{ read.show.back }}$ sends $e_1$ to $({{ read.show[read.show.back].e1 | join(", ") }})$, where $x$ is negative. The quotient $b / a$ cannot tell $(a, b)$ from $(-a, -b)$, two arrows that point in opposite directions. So the arctangent is right when $a > 0$ and $180^\circ$ off when $a < 0$. The arrow of ${{ read.show.back }}$ is at ${{ read.show[read.show.back].towards_y }}^\circ$.

The function `atan2(b, a)` exists for this. It takes $b$ and $a$ separately, looks at both signs, and returns the angle of the arrow $(a, b)$ in the right quadrant. In code, the angle of a similarity matrix `M` is `np.arctan2(M[1, 0], M[0, 0])`, and never the arctangent of a quotient.

## Which sense is positive

The angle of the arrow $(a, b)$ is counted from $x$ towards $y$. To the eye that is {{ read.show.towards_y }} {% if read.frame == "paper" %}on paper, with $y$ up{% else %}on a screen, with $y$ down{% endif %}. {% if read.show.sign > 0 -%}
This page called that sense positive, so the two angles stand as they are: ${{ read.show.A.angle }}^\circ$ for $A$ and ${{ read.show.B.angle }}^\circ$ for $B$.
{%- else -%}
This page called the other sense positive, {{ read.sense }}, so both angles change sign: ${{ read.show.A.angle }}^\circ$ for $A$ and ${{ read.show.B.angle }}^\circ$ for $B$.
{%- endif %}

The angle of ${{ read.show.negative }}$ is negative. An angle found from a cosine alone, as the angle between two descriptors was in *Nearest by Distance, Nearest by Angle*, never is: $\cos\theta = a / s$ says how far the arrow has turned and not which way. The sign of $b$ says which way{% if read.show.sign < 0 %}, and here the convention reverses it{% endif %}.

## The scale is a root

For $A$, $a^2 + b^2 = {{ read.show.A.norm2 }}$. Without the root this is the factor on **areas**: the unit square becomes a square of side ${{ read.show.A.scale }}$, whose area is {{ read.show.A.norm2 }}. Lengths grow by the root of it.

## Next

A turn, a mirror and a scaling like this one keep every square a square. The last map of this problem does not.

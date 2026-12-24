## Your plane

$$
{{ plane.N | tex }} \begin{bmatrix} u \\ v \\ h \end{bmatrix} = {{ plane.r | tex }} \quad\Longrightarrow\quad d = {{ plane.formula }}
$$

At $Q$ it has the disparity ${{ plane.at_q_work }} = {{ plane.at_q }}$.

![The fitted plane as the camera sees it. Along each gray line the plane has one disparity, written at its end. Next to each sample (black) is its leftover. The gray ring marks the centroid of the samples. At $Q$ (green) the number is the disparity of the plane.](figure:plane_fit)

## Measured from the centroid, $h$ drops out

The note told you to start with your third normal equation, ${{ plane.third }}$. Divide it by {{ count }}:

$$
{{ plane.centroid_eq }}
$$

Its numbers are means: the centroid of your pixels is $(\bar{x}, \bar{y}) = ({{ plane.cx }}, {{ plane.cy }})$, and the mean of your disparities is $\bar{d} = {{ plane.cd }}$. So the best plane passes through the centroid of the samples, as the best line did.

{% set s = plane.rows[0] -%}
To remove $h$ with this equation is to measure everything from the centroid. Your first pixel $({{ s.x }}, {{ s.y }})$ becomes $({{ s.dx }}, {{ s.dy }})$, and its disparity ${{ s.d }}$ becomes ${{ s.dd }}$. This is called **centring** the data.

Numbers measured from their mean add up to zero. So every centred column is orthogonal to the column of ones, and the system falls apart: $h$ is gone from the equations of $u$ and $v$. Their numbers are the dot products of the centred columns:

$$
\begin{aligned} {{ plane.centred | join(' \\\\ ') }} \end{aligned}
$$

{% if skew -%}
Each of the two still holds both unknowns, so $u$ and $v$ have to be found together.
{%- else -%}
Your pixels lie so that each of the two holds only one unknown. For most sets of pixels each holds both.
{%- endif %} For a line, centring leaves a single equation, for the slope alone.

The centroid equation then gives $h$:

$$
h = \bar{d} - u\,\bar{x} - v\,\bar{y} = {{ plane.h_work }} = {{ plane.h }}
$$

The slip is to take the mean $\bar{d}$ for $h$. The mean is the disparity of the plane at the centroid, and $h$ is its disparity at the pixel $(0, 0)$.

So every fit in this problem was one move: a row for each measurement, a column for each unknown, and a leftover orthogonal to every column. The next problem, *What a Fit Can Reach*, looks at the other part, the fitted values $A\,w$: they are a projection of $b$.

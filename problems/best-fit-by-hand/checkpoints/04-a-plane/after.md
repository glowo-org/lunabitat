## Your plane

Your samples give

$$
A = {{ plane.A | tex }} \qquad b = {{ dis | tex }}
$$

and the normal equations

$$
{{ plane.N | tex }} \begin{bmatrix} u \\ v \\ h \end{bmatrix} = {{ plane.r | tex }}
$$

Their solution is $(u, v, h) = ({{ plane.u }},\ {{ plane.v }},\ {{ plane.h }})$, so the road is the plane

$$
d = {{ plane.formula }}
$$

At $Q$ it has the disparity ${{ plane.at_q_work }} = {{ plane.at_q }}$.

![The fitted plane as the camera sees it. Each gray line joins pixels to which the plane gives the same disparity, written at its end. Next to each sample (black) is its leftover, measured minus fitted. The gray ring marks the centroid of the samples. At $Q$ (green) the number is the disparity of the plane.](figure:plane_fit)

Sample by sample:

{% for r in plane.rows -%}
- at $({{ r.x }}, {{ r.y }})$ the plane has ${{ r.fit }}$ and the matcher measured ${{ r.d }}$: the leftover is ${{ r.left }}${{ ";" if not loop.last else "." }}
{% endfor %}
No sample is on the plane, and the leftovers add up to zero: ${{ plane.left_sum }} = 0$. As for the line, the leftover is orthogonal to every column of $A$. Multiply each leftover by its $x_i$, or by its $y_i$, and the sum is zero again.

<!-- page -->

## What the tip did

Your third normal equation is ${{ plane.third }}$. Divide it by {{ count }}:

$$
{{ plane.centroid_eq }}
$$

The numbers in it are means. The centroid of your pixels is $(\bar{x}, \bar{y}) = ({{ plane.cx }}, {{ plane.cy }})$, and the mean of your disparities is $\bar{d} = {{ plane.cd }}$. So the equation says that **the best plane passes through the centroid of the samples**, as the best line did.

When you use this equation to remove $h$, you move the origin to the centroid: every pixel is measured from $(\bar{x}, \bar{y})$, and every disparity from $\bar{d}$. This is called **centring** the data.

{% for r in plane.rows -%}
- the pixel $({{ r.x }}, {{ r.y }})$ becomes $({{ r.dx }}, {{ r.dy }})$, and its disparity ${{ r.d }}$ becomes ${{ r.dd }}${{ ";" if not loop.last else "." }}
{% endfor %}
In each of the three centred columns the entries add up to zero, so all of them are orthogonal to the column of ones. That takes $h$ out of the system. Two equations are left, and their numbers are dot products of the centred columns:

$$
\begin{aligned} {{ plane.centred | join(' \\\\ ') }} \end{aligned}
$$

{% if skew -%}
The two equations share the term with ${{ plane.sxy }}$: your centred $x$ column and your centred $y$ column are not orthogonal, so $u$ and $v$ have to be found together. It is tempting to take the first equation for $u$ alone, ${{ plane.u_alone_work }}$. That is not your $u = {{ plane.u }}$, because the equation also holds $v$.
{%- else -%}
Your pixels lie so that one more term is gone: the centred $x$ column is orthogonal to the centred $y$ column. Then each equation holds one unknown, and each slope is a fit with one unknown, as in checkpoint 1: $u = {{ plane.u_work }}$ and $v = {{ plane.v_work }}$. Do not count on this. For most sets of pixels the two equations share a term, and $u$ and $v$ have to be found together.
{%- endif %}

Last, the centroid equation gives $h$:

$$
h = \bar{d} - u\,\bar{x} - v\,\bar{y} = {{ plane.h_work }} = {{ plane.h }}
$$

Mind the difference between $\bar{d}$ and $h$. The mean ${{ plane.cd }}$ is the disparity of the plane at the centroid. But $h$ is its disparity at the pixel $(0, 0)$, a corner of the image.{% if plane.h_negative %} Yours is negative, and that is no mistake: at $(0, 0)$ you read the plane extended beyond the road. The road is not seen there. The pixels where the plane has disparity 0 form the horizon, and $(0, 0)$ lies above it.{% endif %}

Code centres its data too, for another reason. Pixel coordinates are in the hundreds and their squares in the tens of thousands, next to a column of ones. After centring, and scaling, the numbers of $A^\top A$ are close in size, and the solution loses less precision. *Homography from Point Matches* normalises its points for the same reason.

## Why not three samples?

Three of your samples already fix a plane. The plane through your first three is $d = {{ plane.three_formula }}$. It fits those three exactly. {{ plane.rest }} At $Q$ it gives ${{ plane.three_at_q }}$, not ${{ plane.at_q }}$. Choose three other samples and you get yet another plane. The least-squares plane uses every sample, and it does not depend on their order.

This is why more samples than unknowns is good news. Each sample carries a little noise, and in a fit through all of them the noise partly cancels.

## Three lines to keep

- One row for each measurement, one column for each unknown: $A\,w \approx b$.
- The leftover $b - A\,w$ is shortest when it is orthogonal to every column of $A$. That gives the normal equations, $A^\top A\,w = A^\top b$.
- With one column $a$ the answer is a projection, $w = \frac{a \cdot b}{a \cdot a}$. With the column of ones alone it is the mean.

In numpy, `np.linalg.lstsq(A, b, rcond=None)[0]` returns this $w$.

## What to practise next

- *What a Fit Can Reach*, the next problem of this block: the fitted values $A\,w$ as a projection of $b$, and the matrix that does it.
- *Lucas–Kanade Flow*: the same normal equations in code, with image gradients in $A$, once for every window of an image.
- *Robust Line Fitting*: what to do when some of the points are plainly wrong.

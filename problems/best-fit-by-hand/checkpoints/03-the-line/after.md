## Your line

$$
y = {{ line.formula }}
$$

![Your four points and their least-squares line (green). Each purple segment is a leftover, straight along its column, with its value. The hollow point is the centroid of the four points.](figure:fitted_line)

Column by column:

{% for r in line.rows -%}
- in column ${{ r.x }}$ the line is at ${{ r.fit }}$ and the point at ${{ r.y }}$: the leftover is ${{ r.left }}${{ ";" if not loop.last else "." }}
{% endfor %}
The sum of their squares is ${{ line.sse_work }} = {{ line.sse }}$.

Look at the picture once more: not one of the four points is on the line. The line that is best for all of them passes through none of them.

## What the two equations say

Add up your four leftovers:

$$
{{ line.left_sum }} = 0
$$

Now multiply each leftover by its $x_i$ first:

$$
{{ line.left_x }} = 0
$$

Neither zero is a coincidence. These are your two normal equations, read as "the leftover is orthogonal to each column of $A$".

- **Orthogonal to the column of ones:** the leftovers add up to zero. The points lie as much above the line as below it. There is more in this equation. Divide $m \sum x_i + 4q = \sum y_i$ by 4, and it says that the line passes through the **centroid** of the points, the mean of the $x_i$ and the mean of the $y_i$. Yours is $({{ line.centroid | join(', ') }})$.
- **Orthogonal to the $x$ column:** the leftovers do not lean. If they were negative on the left and positive on the right, a line with a larger slope would fit better.

<!-- page -->

## Lines that look right

- **Through two of the points.** The line through your first and your last point is $y = {{ line.two_formula }}$. It fits those two exactly and leaves all the error to the other two. Its sum of squares is ${{ line.two_sse }}$, against your ${{ line.sse }}$.
- **The mean of the slopes.** From each point to the next, the slopes are {{ line.slopes }}. Their mean is ${{ line.slope_mean }}$, and that is not your $m = {{ line.m }}$. {% if line.even %}Your columns are evenly spaced, so in this mean the two middle points cancel: it is the slope from the first point to the last, and the middle points have no say.{% else %}This mean gives a short step between two columns the same vote as a long one. But noise changes the slope of a short step much more.{% endif %}
- **Distances at a right angle.** If you measured each distance at a right angle to the line, its square would be your squared leftover divided by $1 + m^2 = {{ line.one_plus }}$, and their sum would be ${{ line.square_distances }}$. Making *those* distances small is another problem, called **total least squares**. It treats $x$ and $y$ alike. It needs eigenvectors from a later block, and *Robust Line Fitting* uses it.

## One bad point

Least squares squares the leftovers. So a point that is far off counts much more than the others: ten times as far, a hundred times the weight. One wrong edge point, on a shadow or a crack in the road, pulls the whole line towards itself. *Robust Line Fitting* starts from this weakness: it first decides which points to trust, and only then fits.

## Next

A line has two unknowns, but the method does not care how many there are. One more unknown is one more column in $A$. The last checkpoint fits a plane.

## The leftovers balance

Your line is

$$
y = {{ line.formula }}
$$

![Your four points and their least-squares line (green). Each purple segment is a leftover, with its value. The hollow point is the centroid of the four points.](figure:fitted_line)

The sum of the squared leftovers is ${{ line.sse_work }} = {{ line.sse }}$. Not one of your four points is on the best line, but their leftovers balance. Add them up, then add them up again with each one multiplied by its $x_i$:

$$
{{ line.left_sum }} = 0
$$

$$
{{ line.left_x }} = 0
$$

These are your two normal equations: the leftover is orthogonal to each column of $A$.

- **Orthogonal to the column of ones:** the points lie as much above the line as below it. Divide this equation, $m \sum x_i + 4q = \sum y_i$, by 4, and it says that the line passes through the **centroid** of the points, the mean of the $x_i$ and the mean of the $y_i$. Yours is $({{ line.centroid | join(', ') }})$.
- **Orthogonal to the $x$ column:** the leftovers do not lean. If they were negative on the left and positive on the right, a line with a larger slope would fit better.

## A line through two of the points

The line through your first and your last point, $y = {{ line.two_formula }}$, fits those two exactly and leaves all the error to the other two. Its sum of squares is ${{ line.two_sse }}$, against your ${{ line.sse }}$.

Least squares counts every point, a wrong one too. A point ten times as far off counts a hundred times as much, so one edge found on a shadow pulls the whole line towards itself. *Robust Line Fitting* first decides which points to trust.

## Next

One more unknown is one more column in $A$. The last checkpoint fits a plane.

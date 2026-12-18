## Your normal equations

Your four points give

$$
A = {{ line.A | tex }} \qquad b = {{ ys | tex }}
$$

and the two sides of the normal equations are

$$
A^\top A = {{ line.N | tex }} \qquad A^\top b = {{ line.r | tex }}
$$

![Your $A$ and your $A^\top A$. Each cell of $A^\top A$ is the dot product of two columns of $A$: the $x$ column with itself (blue), the column of ones with itself (orange), and one column with the other (purple).](figure:normal_cells)

## Where each number comes from

- **Top left:** the $x$ column with itself, ${{ line.sxx_work }} = {{ line.sxx }}$. It is the sum of the $x_i^2$.
- **The two purple cells:** the $x$ column with the column of ones. The ones only add up the $x_i$: ${{ line.sx_work }} = {{ line.sx }}$. Both cells hold this number, because the order in a dot product does not matter. So $A^\top A$ is symmetric, for every $A$. *Points as Rows* showed why.
- **Bottom right:** the column of ones with itself, $1 + 1 + 1 + 1 = 4$. It is the number of points.
- **In $A^\top b$:** the $x$ column with $b$, ${{ line.sxy_work }} = {{ line.sxy }}$, and the column of ones with $b$, ${{ line.sy_work }} = {{ line.sy }}$.

So the normal equations of a line always have this form, for $n$ points:

$$
\begin{bmatrix} \sum x_i^2 & \sum x_i \\[0.4em] \sum x_i & n \end{bmatrix} \begin{bmatrix} m \\[0.4em] q \end{bmatrix} = \begin{bmatrix} \sum x_i y_i \\[0.4em] \sum y_i \end{bmatrix}
$$

Four points or four thousand, it makes no difference. A new point adds one row to $A$ and one term to each sum, and the system stays two by two. This is how code fits a line to all the edge points of an image in one pass: it keeps five sums. *Lucas–Kanade Flow* builds the same kind of matrix for every window, with image gradients in the two columns.

## Three slips

- **The columns in the other order.** With the ones in the first column the unknowns are $(q, m)$, and everything turns round: $A^\top A$ becomes ${{ line.swapped | tex }}$. That is a correct system for $(q, m)$, but not the one this page asked for.
- **The sum first, the product after.** The top left entry is the sum of the squares, ${{ line.sxx }}$. It is not the square of the sum, ${{ line.sx }}^2 = {{ line.sx_squared }}$. In the same way, $\sum x_i y_i = {{ line.sxy }}$ is not $\sum x_i \cdot \sum y_i = {{ line.sx_sy }}$.
- **The ones count.** The bottom right entry is not $1 \cdot 1 = 1$. A dot product has one term for each row of $A$, so this entry counts the points.

## Next

Two equations and two unknowns: this system has exactly one solution. Solve it, and you have the line.

## One equation for each unknown

Your normal equations are

$$
{{ line.N | tex }} \begin{bmatrix} m \\ q \end{bmatrix} = {{ line.r | tex }}
$$

![Your $A$ and your $A^\top A$. Each cell of $A^\top A$ is the dot product of two columns of $A$: the $x$ column with itself (blue), the column of ones with itself (orange), and one column with the other (purple).](figure:normal_cells)

A dot product with the column of ones only adds up, and the ones with themselves count the points. So when you fit a line to $n$ points, the cells are always these sums:

$$
\begin{bmatrix} \sum x_i^2 & \sum x_i \\[0.4em] \sum x_i & n \end{bmatrix} \begin{bmatrix} m \\[0.4em] q \end{bmatrix} = \begin{bmatrix} \sum x_i y_i \\[0.4em] \sum y_i \end{bmatrix}
$$

Four points or four thousand, the system stays two by two: a new point only adds one term to each sum. That is why *Lucas–Kanade Flow* can afford to solve such a system for every window of an image.

## Why every column

Suppose the leftover still had a part along one of the columns. Then you could change the unknown of that column a little, as you changed the gain in checkpoint 1, and take that part away. The leftover would be shorter. So the shortest one has no part along any column.

## Square first, then add

The top left cell is the sum of the squares, ${{ line.sxx_work }} = {{ line.sxx }}$. The slip is to add first: the square of the sum is ${{ line.sx }}^2 = {{ line.sx_squared }}$.

## Next

Two equations and two unknowns: solve them, and you have the line.

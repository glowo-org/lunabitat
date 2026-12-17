## None

Frame {{ show.other }} has the disparities ${{ show.off | join(', ') }}$. The same three row operations leave

$$
\begin{aligned} {{ show.rows[0] }} &= {{ show.off[0] }} \\ {{ show.rows[1] }} &= {{ show.off_f2 }} \\ 0 &= {{ show.gap }} \end{aligned}
$$

The first two samples ask for a disparity of ${{ show.needed }}$ at the third pixel, the matcher says ${{ show.off[2] }}$, and the gap of ${{ show.gap }}$ is what the last row is left with. The equation $0 = {{ show.gap }}$ is false for every $u$, $v$ and $h$: this system has **no solution**.{% if (show.needed | string).startswith('-') %} A negative disparity is a sign of its own: no surface in front of the camera has one, so these samples cannot come from one plane.{% endif %}

![Both frames along the line of your pixels. Frame {{ show.flat }}: the three disparities lie on one straight line. Frame {{ show.other }}: the third one (red) misses the disparity that the line asks for (hollow dot) by the gap.](figure:two_profiles)

Along a line of the image, the disparity of a plane changes evenly, and the three disparities of frame {{ show.other }} do not.

## A line of them

Frame {{ show.flat }} has the disparities ${{ show.fit | join(', ') }}$. Here the last row reads $0 = 0$, and with $h = 0$ the two rows above it give one solution:

$$
q_0 = {{ show.particular | tex }}
$$

The null space of $S$ comes from the same two rows with zeros on the right. There is one free variable, $h$, so there is one special solution:

$$
n = {{ show.null | tex }}{% if show.null != show.pixel_line %} \qquad \text{or a multiple of it, such as} \qquad {{ show.pixel_line | tex }}{% endif %}
$$

This vector means something in the image. ${{ show.line_formula }} = 0$ is the line through your three pixels, and $Sn = 0$ says exactly that: each row of $S$ is a pixel $(x, y, 1)$, and its dot product with the line is 0. The cross product of two of the pixels gives the same line. In checkpoint 2 the rows were lines, and the null space was the point on them. Here the rows are points, and the null space is the line through them.

All the planes through the three samples are

$$
q = q_0 + t\,n \qquad \text{for any number } t
$$

In checkpoint 3 you picked one of these by its $h$, for another right-hand side. Since $n$ ends in 1 and $q_0$ in 0, the $t$ of a solution is its $h$.

Adding $t\,n$ to a plane adds $t$ times a function that is 0 at all three pixels. So the three disparities stay as they are, and the plane turns about the three samples like a door on its hinges. In the space of $(u, v, h)$, these solutions are a point, $q_0$, plus all the multiples of one direction: a **line of them**.

## One

The fourth pixel is not on the line of the other three, so $n$ is not 0 there: it gives the pixel $({{ Q | join(', ') }})$ the value ${{ show.null_at_q }}$. The plane $q_0$ gives that pixel the disparity ${{ show.particular_at_q }}$, and the sample says ${{ dq }}$. So

$$
{{ show.particular_at_q }} + t \cdot {{ show.null_at_q_factor }} = {{ dq }} \qquad t = {{ show.step }}
$$

$$
q = q_0 + {{ show.step_n }} = {{ show.best | tex }} \qquad d = {{ show.best_formula }}
$$

![The image as a floor, and disparity as height. The three samples of frame {{ show.flat }} (blue posts) stand along one line of the floor; planes through their tops turn about it (purple, dashed), and the post at $Q$ (orange) picks the green one.](figure:planes_on_a_hinge)

Four samples, three of them on a line and one off it, give three independent equations for three unknowns: rank 3, no free variable, **exactly one** solution.

<!-- page -->

## Counting solutions

Reduce the system, right-hand side included, and look at two things.

- **A row $0 = r$ with $r$ not zero.** Then there is no solution, whatever the rest looks like.
- **Otherwise, the free variables.** The solutions are one solution plus the null space, and the dimension of the null space is the number of unknowns minus the rank. With no free variable that is exactly one solution, with one free variable a line of them, with two a plane of them.

A square matrix whose rank is below its size has a free variable, and a row of zeros with it. So for such a matrix the answer is never "exactly one". It is none or infinitely many, and the right-hand side decides which. Your $S$ gave both, one frame apart.

Four slips on the way:

- **The gap from a right-hand side left behind.** As in checkpoint 3, the last multiplier works on the second entry as the first step left it, ${{ show.off_f2 }}$. With the ${{ show.off[1] }}$ of the page, the last row would show ${{ show.gap_stale }}$.
- **A direction in the image is not a direction of solutions.** Your pixels run along ${{ show.pixel_step | tex }}$ in the image, but $S$ does not send that vector to zero. The null space lives in the space of the unknowns $(u, v, h)$, and what it holds is a line of the image.
- **The transpose, again.** The third pixel is a combination of the first two, and the coefficients of that combination are sent to zero by $S^\top$, not by $S$. They say how the rows depend on each other, as the coefficients of the three lines did in checkpoint 2.
- **One solution is not the solution.** $q_0$ fits the three samples, and so does every $q_0 + t\,n$. If you stop at the first solution you find, you claim a tilt that the three samples never measured.

## Where vision counts solutions

**Vanishing points.** Three lane markings through one point gave a matrix of rank 2, and its null space was the vanishing point. Lines found in a real image carry noise: three of them almost never pass through one pixel, so the rank is 3 and the null space holds only the zero vector. Then the question becomes "which $p$ makes $Ap$ as small as possible?". That is least squares, in a later block.

**A homography is a null space.** In *Homography from Point Matches* each match gives two equations for the nine entries of $H$, with zeros on the right. Four matches give a matrix of eight rows and nine columns: rank 8, and a null space of dimension 1. That null space is the homography, and its one dimension is the free scale of $H$.

**Degenerate configurations.** Put three of those four points on one line, in both images, and the rank falls below 8. The null space grows, and no single homography is the answer. The same happens to `cv2.getAffineTransform` when its three points are on a line: its matrix is your $S$. Code that estimates from the smallest possible sample, as *Robust Line Fitting* does, has to recognise such samples and draw again.

**A matrix that is singular on purpose.** The fundamental matrix of *Fundamental Matrix from Point Matches* has three rows and three columns, and it must have rank 2. Its null space is one point of the image, the epipole, where all the epipolar lines of that image meet. The eight-point algorithm ends by forcing the rank down to 2.

**Rank in floating point.** Measured numbers never leave an exact row of zeros. `np.linalg.matrix_rank` and `scipy.linalg.null_space` do not run the elimination of this problem: they use a decomposition from a later block, and they treat everything below a tolerance as zero. The counting is the same.

## Two lines to keep

$$
\text{all the solutions of } Ax = b \;=\; \text{one solution} \;+\; \text{the null space of } A
$$

$$
\text{dimension of the null space} = \text{number of columns} - \text{rank}
$$

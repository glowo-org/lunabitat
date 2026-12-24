## One solution plus the null space

You saw that $q_0 + n$ solves $Sq = b$ whenever $q_0$ does. There are no other solutions: if $q_1$ is any solution, then $S\,(q_1 - q_0) = b - b = 0$, so $q_1$ is $q_0$ plus a vector of the null space. This works for every matrix $A$. If $Ax = b$ has a solution at all, then

$$
\text{all the solutions of } Ax = b \;=\; \text{one solution} \;+\; \text{the null space of } A
$$

Your samples show all three cases.

**None.** In frame {{ show.other }}, the row operations leave $0 = {{ show.gap }}$ in the last row. That is false for every $u$, $v$ and $h$.

**A line of them.** In frame {{ show.flat }}, the last row reads $0 = 0$. With $h = 0$, the two rows above it give one solution, $q_0$. With $h = 1$ and zeros on the right, they give the basis $n$ of the null space:

$$
q_0 = {{ show.particular | tex }} \qquad n = {{ show.null | tex }} \qquad q = q_0 + t\,n \ \text{ for any number } t
$$

$Sn = 0$ says that $n$, read as a plane, has disparity 0 at all three pixels. So adding $t\,n$ leaves the three samples as they are, and turns the plane about them like a door on its hinges.

**One.** At the fourth pixel, $q_0$ has the disparity ${{ show.particular_at_q }}$ and $n$ has ${{ show.null_at_q }}$. The sample says ${{ dq }}$, so

$$
{{ show.particular_at_q }} + t \cdot {{ show.null_at_q_factor }} = {{ dq }} \quad\Longrightarrow\quad t = {{ show.step }}, \qquad q = q_0 + {{ show.step_n }} = {{ show.best | tex }}
$$

![The image as a floor, and disparity as height. Many planes pass through the tops of the three blue posts, the samples of frame {{ show.flat }}: two are drawn in purple. The post at $Q$ (orange) picks the green one.](figure:planes_on_a_hinge)

$Q$ is not on the line of the other three pixels, so its equation says something new: the rank is now 3, and no variable is free.

## How many solutions?

Reduce the system, right-hand side included.

- **A row says $0 = r$, with $r$ not zero**: no solution.
- **No such row**: the dimension of the null space, the number of unknowns minus the rank, is the freedom that is left. If it is 0, there is exactly one solution; if it is 1, a line of them; if it is 2, a plane of them.

The slip is to stop at the first solution you find. $q_0$ fits the three samples of frame {{ show.flat }} perfectly, but its tilt is one that they never measured.

*Homography from Point Matches* rests on this count. Four matches give eight equations for the nine entries of $H$, with zeros on the right: rank 8, and a null space of dimension 1, which is $H$ with its free scale. Put three of the four points on one line in both images, and the rank falls: the four matches no longer fix one homography.

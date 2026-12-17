## Two pivots

$$
R = {{ show.R | tex }}
$$

The pivots are in columns {{ show.pivot_columns }}, and the last row is zero.{% if swap %} Your first line has no $x$ in it, so column 1 had no pivot for row 1, and two rows had to change places before anything else.{% endif %}{% if mode == "parallel" %} Column 2 got no pivot: when row 1 cleared column 1, it cleared column 2 at the same time, and the search went on in column 3.{% endif %}

The number of pivots of $R$ is the **rank** of the matrix. Your $A$ has rank 2.

Read the rows of $R$ as lines, the same way you read the rows of $A$. Call the first two rows $r_1$ and $r_2$.

{% if mode == "meet" -%}
![Left: your three lines. Right: $r_1$ is a vertical line and $r_2$ a horizontal one, and they cross where your three lines meet. The third row of $R$ is zero, so it is no line at all.](figure:reduced_lines)

Elimination swapped your three lines for two simpler ones through the same point, and the third line disappeared.
{%- else -%}
![Left: your three lines. Right: $r_1$ is the line through $(0, 0)$ that runs the same way as yours. $r_2 = (0, 0, 1)$ says $1 = 0$ for every pixel, so no pixel is on it. The third row of $R$ is zero.](figure:reduced_lines)

Elimination swapped your three lines for one line and the row $(0, 0, 1)$. That row is the equation $w = 0$ for $p = (x, y, w)$. No pixel has $w = 0$, because a pixel ends in 1. Keep this in mind for the next checkpoint.
{%- endif %}

## Three lines, two of them independent

A row of zeros means that one of the three equations said nothing new. You can check this on the lines themselves:

$$
l_3 = {{ show.dependency }}
$$

Check it entry by entry. The third line is a combination of the first two. So when $l_1 \cdot p = 0$ and $l_2 \cdot p = 0$, you get $l_3 \cdot p = 0$ for free: the third equation rules out nothing that the first two allow.

Nobody told elimination this. It subtracted rows from rows until one of them became all zeros. The rank counts the equations that are **independent**. You cannot see that by looking at $A$: there all three rows look equally full.

## Three ways to stop too early

- **Zeros below the pivots only.** That is where *Three Matches, One Affine Map* stopped. With the pivots scaled to 1 it gives

$$
{{ show.E | tex }}
$$

This is an echelon form, but not the reduced one: condition 4 wants zeros above each pivot as well.

- **Pivots left as they came.** Clear every column but never divide a row, and you get

$$
{{ show.G | tex }}
$$

It has the same solutions, but condition 2 wants each pivot to be 1. Without that rule there would be no single form to end at.

- **Three rows, so three pivots.** The identity matrix is the reduced form of a matrix whose three rows are independent. For such a matrix, $Ap = 0$ leaves only $p = (0, 0, 0)$, which is no pixel. Your matrix has a row to spare.

## Next

$R$ has the same solutions as $A$, and it is built to be read. The next checkpoint reads it.

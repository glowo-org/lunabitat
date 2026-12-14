## What the result shows

{% set s = show.second -%}
{% if case == "landings" -%}
Row 2 of $H$ is ${{ s.ratio }}$ times row 1: $H$ has rank 1, and both of its columns are multiples of $({{ s.u | join(", ") }})$. What it does to a point $(x, y)$ depends on one number only, ${{ s.form }}$. The third column of $M$ decides the rest.

{% if s.rank == 1 -%}
Here it is $h - P = ({{ s.last | join(", ") }})$, a multiple of $({{ s.u | join(", ") }})$ like the other two. Row 2 of $M$ is still ${{ s.ratio }}$ times row 1, elimination leaves a single pivot, and $M$ has **rank 1**. Two unknowns are free, so a basis of the null space has **two** vectors, the number of columns minus the rank, $3 - 1$. One choice:

$$
({{ s.kernel[0] | join(", ") }}) \qquad \left({{ s.kernel[1] | join(", ") }}\right)
$$

The first has $w = 0$: it is a direction in the source that $F$ cannot see. The second has $w = 1$: it is a point of the source that lands on $P$. So $P$ is reached, and by a whole line of source points, that one point plus every multiple of the direction. A single vector cannot say both things.
{%- else -%}
Here it is $h - P = ({{ s.last | join(", ") }})$, which is not a multiple of $({{ s.u | join(", ") }})$. Row 2 of $M$ is no longer a multiple of row 1, elimination leaves pivots in columns 1 and 3, and $M$ has **rank 2**. One unknown is free, so a basis of the null space has **one** vector, the number of columns minus the rank, $3 - 2$:

$$
({{ s.kernel[0] | join(", ") }})
$$

It has $w = 0$: it is a direction in the source that $F$ cannot see. No multiple of it has $w = 1$, so no point of the source lands on $P$. With another $P$ the third column can fall in line with the other two. Then the rank is 1, and the basis has two vectors.
{%- endif %}

Every output of $F$ is $h$ plus a multiple of $({{ s.u | join(", ") }})$. So the whole source image lands on one line of the output, and that line meets the {{ second.line }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$ in the point $({{ s.reached | join(", ") }})$ and nowhere else.

The source points sent there solve $H z = ({{ s.reached | join(", ") }}) - h = ({{ s.moved | join(", ") }})$. Both equations say the same thing, ${{ s.equation }}$. With ${{ second.pin }} = {{ second.pin_value }}$ that fixes ${{ s.kept }}$, and the other solutions follow along the direction that $H$ sends to zero:

$$
z = \left({{ s.member | join(", ") }}\right) + \lambda\,({{ s.null | join(", ") }})
$$

One solution plus the null space of $H$ is all of them. For an output point off the line there is none.

$F$ came out like this because the three landing points of its matches were on one line. A warp fitted to them flattens the picture onto that line.
{%- else -%}
The three source points lie on one line, ${{ s.line }}$. Row 3 of $K$ is then a combination of rows 1 and 2, elimination leaves a row of zeros, and $K$ has **rank 2**. One unknown is free, and the null space has one basis vector:

$$
n = ({{ s.null | join(", ") }})
$$

Its dimension is the number of columns minus the rank, $3 - 2$. The vector holds the three numbers of the line: $n \cdot (x_i, y_i, 1) = 0$ says that point $i$ is on it.

The right-hand side came out of the elimination as $\left({{ s.z | join(", ") }}\right)$. Its last entry is 0 as well, so the row of zeros reads $0 = 0$ and the system has solutions. The one with ${{ second.pin }} = 0$ is $\left({{ s.member | join(", ") }}\right)$, the row $x' = {{ s.formula }}$, and the other solutions follow along the null space:

$$
r = \left({{ s.member | join(", ") }}\right) + \lambda\,({{ s.null | join(", ") }})
$$

One solution plus the null space is all of them. $Q$ lies on the line of the three points, so $n \cdot ({{ second.Q | join(", ") }}, 1) = 0$, and the part $\lambda\,n$ adds nothing to its $x'$: every solution gives $Q$ the $x' = {{ s.k }}$. At a point off the line the solutions disagree. Three matches on one line say where the points of that line go, and nothing about the rest of the picture.
{%- endif %}

A singular matrix does not mean "no solution". It means none for most right-hand sides, and a whole line of them for the rest.

If this checkpoint cost you more than it should, the practice problem for it is *None, One or a Line of Them*.

<!-- page -->

## One question, four pieces

The block puts one question to a system $Ax = b$: how many solutions it has, and which. The four checkpoints answered it for one warp.

**Elimination** found the warp. $U$ had three pivots, none of them zero, so each row of $G$ was the only solution of its system.

**The determinant** was in the matches all along. The product of the three pivots is $\det K = {{ show.detK }}$, twice the signed area of the triangle of the three source points, by the sign rule of checkpoint 2. The same number for the three landing points is ${{ show.detD }}$, and ${{ show.detD }} / {{ show.detK_br }} = {{ show.det }}$ is $\det A$: the warp multiplied the area of that triangle as it multiplies every area.

**The inverse** exists because $\det A$ is not 0. Every point of the output has exactly one source point, and $N$ finds it.

**Rank and null space** take over where a determinant is 0. {% if case == "landings" -%}
In the second estimate it was the warp itself that lost rank: an output point has no source point or a whole line of them, and the null space of $M$ told which of the two holds for $P$. Another attempt may show the other failure, three source points on one line, where it is the system for the warp that loses rank.
{%- else -%}
In the second estimate it was the system for the warp that lost rank: it has no solution or a whole line of them, and the null space holds the difference between any two. Another attempt may show the other failure, three landing points on one line, where the system is sound and the warp it gives has no inverse.
{%- endif %}

In OpenCV the first three pieces have names. `cv2.getAffineTransform` solves the system of checkpoint 1, by elimination with row exchanges. `cv2.invertAffineTransform` builds the $N$ of checkpoint 3, and `cv2.warpAffine` runs the loop that needs it. The fourth piece is the reason why code that estimates a warp from matches first makes sure that its points are not on one line.

## The block is done

With this gate accepted, the block *Linear systems, inverses and determinants* is behind you.

The next block is *Bases, change of basis and orthogonality*.

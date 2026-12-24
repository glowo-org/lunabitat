{% set s = show.second -%}
## No solution, or a whole line of them

{% if case == "landings" -%}
Row 2 of $H$ is ${{ s.ratio }}$ times row 1, so $H$ has rank 1, and every output of $F$ is $h$ plus a multiple of $({{ s.u | join(", ") }})$. The whole source image lands on one line of the output, because the three landing points of the matches were on that line. A point off this line has no source point, and a point on it has a whole line of them.

![Every output of $F$ lies on the purple line. The green line holds the source points that $F$ sends to the green point{% if s.rank == 1 %}, the orange line those it sends to $P${% else %}. No source point is sent to $P$ (hollow){% endif %}.](figure:flat_estimate)

{% if s.rank == 1 -%}
**Your $P$ is on the line.** The third column of $M$, $h - P = ({{ s.last | join(", ") }})$, is a multiple of $({{ s.u | join(", ") }})$ like the other two. So $M$ has rank 1, and a basis of its null space has $3 - 1 = 2$ vectors, for example

$$
({{ s.kernel[0] | join(", ") }}) \qquad \left({{ s.kernel[1] | join(", ") }}\right)
$$

The first has $w = 0$: it is a direction in the source along which $F$ does not change. The second has $w = 1$: it is a source point that lands on $P$.
{%- else -%}
**Your $P$ is off the line.** The third column of $M$, $h - P = ({{ s.last | join(", ") }})$, is not a multiple of $({{ s.u | join(", ") }})$. So $M$ has rank 2, and a basis of its null space has $3 - 2 = 1$ vector, for example $({{ s.kernel[0] | join(", ") }})$. It has $w = 0$: it is a direction in the source along which $F$ does not change, not a source point that lands on $P$.
{%- endif %}

**The {{ second.line }} ${{ "x" if second.line == "column" else "y" }} = {{ second.at }}$** meets the line of the outputs at $({{ s.reached | join(", ") }})$. For the source points sent there, both rows of $H z = ({{ s.reached | join(", ") }}) - h$ say the same: ${{ s.equation }}$. One solution is yours, and the others lie along the direction that $H$ sends to zero:

$$
z = \left({{ s.member | join(", ") }}\right) + \lambda\,({{ s.null | join(", ") }})
$$

{% if s.rank == 1 -%}
The slip here is to stop at one basis vector, the direction $({{ s.kernel[0] | join(", ") }})$. It does not say whether any source point lands on $P$.
{%- else -%}
The slip here is to count with the rank of $H$, and to look for $3 - 1 = 2$ vectors. The null space is that of $M$, and its third column raises the rank to 2.
{%- endif %}
{%- else -%}
The three source points lie on one line, ${{ s.line }}$. So $K$ has only rank 2, and a basis of its null space has $3 - 2 = 1$ vector, for example the three numbers of that line:

$$
n = ({{ s.null | join(", ") }})
$$

![The three source points and $Q$ all lie on the green line ${{ s.line }}$.](figure:points_on_line)

With a singular $K$, a system has no solution or a whole line of them. Yours has a line: elimination turns the right-hand side into $\left({{ s.z | join(", ") }}\right)$, so the row of zeros reads $0 = 0$. One solution is the one with ${{ second.pin }} = 0$, and the others differ from it by a multiple of $n$:

$$
r = \left({{ s.member | join(", ") }}\right) + \lambda\,n
$$

$Q$ is on the line of the three points, so $n \cdot ({{ second.Q | join(", ") }}, 1) = 0$, and $\lambda\,n$ adds nothing to its $x'$. Every solution gives $Q$ the $x' = {{ s.k }}$. At a point off the line, the solutions disagree: three matches on one line say nothing about the rest of the picture.

The slip here is to count the solution with ${{ second.pin }} = 0$ as a second basis vector. $K$ sends it to the right-hand side, not to zero, so it is not in the null space.
{%- endif %}

If this checkpoint was harder than it should be, the practice problem for it is *None, One or a Line of Them*.

## The block is done

With this gate accepted, the block *Linear systems, inverses and determinants* is behind you.

The next block is *Bases, change of basis and orthogonality*, and it starts with *A Grid of Your Own*. There, the $A z + t$ of this gate gets another meaning: $z$ is an address on a slanted grid, the columns of $A$ are the steps of the grid, and $t$ is the point where it starts.
